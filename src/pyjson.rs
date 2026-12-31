//! JSON as Python's `json.dumps(o, separators=(",", ":"), ensure_ascii=False)` writes it.
//!
//! Floats print as Python's `repr` (`1.0`, `1e-05`), integers without a
//! point; `num` applies the site's rounding rule (`build_site.plain`) first:
//! non-finite → null, `nd = 0` → the integer `round(x)`, else `round(x, nd)`.

use crate::stats::{py_repr, py_round};

#[derive(Clone, Debug, PartialEq)]
pub enum J {
    Null,
    Bool(bool),
    Int(i64),
    Num(f64),
    Str(String),
    Arr(Vec<J>),
    Obj(Vec<(String, J)>),
}

/// `plain(x, nd)` of one float.
pub fn num(x: f64, nd: usize) -> J {
    if !x.is_finite() {
        J::Null
    } else if nd == 0 {
        J::Int(x.round_ties_even() as i64)
    } else {
        J::Num(py_round(x, nd))
    }
}

/// `plain(x, nd)` of a missing-or-float value.
pub fn opt(x: Option<f64>, nd: usize) -> J {
    x.map_or(J::Null, |x| num(x, nd))
}

pub fn s(x: &str) -> J {
    J::Str(x.to_string())
}

/// A string, null when empty (the snapshot's missing text).
pub fn opt_s(x: &str) -> J {
    if x.is_empty() {
        J::Null
    } else {
        s(x)
    }
}

/// A pandas integer column after a reindex: integers while complete, floats once any value is missing.
pub fn ints(v: &[Option<i64>], nd: usize) -> J {
    if v.iter().all(Option::is_some) {
        J::Arr(v.iter().map(|x| J::Int(x.unwrap())).collect())
    } else {
        J::Arr(v.iter().map(|x| opt(x.map(|x| x as f64), nd)).collect())
    }
}

impl From<&serde_json::Value> for J {
    fn from(v: &serde_json::Value) -> J {
        use serde_json::Value as V;
        match v {
            V::Null => J::Null,
            V::Bool(b) => J::Bool(*b),
            V::Number(n) => n
                .as_i64()
                .map_or_else(|| J::Num(n.as_f64().unwrap()), J::Int),
            V::String(x) => J::Str(x.clone()),
            V::Array(a) => J::Arr(a.iter().map(J::from).collect()),
            V::Object(o) => J::Obj(o.iter().map(|(k, v)| (k.clone(), J::from(v))).collect()),
        }
    }
}

impl J {
    pub fn dump(&self) -> String {
        let mut out = String::new();
        self.write(&mut out, None, false);
        out
    }

    /// As `json.dumps(o, indent=2)` writes it: two-space indent, characters above U+007F escaped.
    pub fn pretty(&self) -> String {
        let mut out = String::new();
        self.write(&mut out, Some(0), true);
        out
    }

    /// Compact at depth None; else indented, this value at depth d.
    fn write(&self, out: &mut String, depth: Option<usize>, ascii: bool) {
        match self {
            J::Null => out.push_str("null"),
            J::Bool(b) => out.push_str(if *b { "true" } else { "false" }),
            J::Int(i) => out.push_str(&i.to_string()),
            J::Num(x) if x.is_finite() => out.push_str(&py_repr(*x)),
            J::Num(x) => out.push_str(if x.is_nan() {
                "NaN"
            } else if *x > 0.0 {
                "Infinity"
            } else {
                "-Infinity"
            }),
            J::Str(x) => quote(x, ascii, out),
            J::Arr(a) => items(out, depth, ['[', ']'], a.len(), |k, out, d| {
                a[k].write(out, d, ascii)
            }),
            J::Obj(o) => items(out, depth, ['{', '}'], o.len(), |k, out, d| {
                quote(&o[k].0, ascii, out);
                out.push_str(if d.is_some() { ": " } else { ":" });
                o[k].1.write(out, d, ascii);
            }),
        }
    }
}

/// n items between the brackets, each written by item at the inner depth.
fn items(
    out: &mut String,
    depth: Option<usize>,
    [open, close]: [char; 2],
    n: usize,
    mut item: impl FnMut(usize, &mut String, Option<usize>),
) {
    out.push(open);
    let inner = depth.map(|d| d + 1);
    for k in 0..n {
        if k > 0 {
            out.push(',');
        }
        if let Some(d) = inner {
            out.push('\n');
            out.push_str(&"  ".repeat(d));
        }
        item(k, out, inner);
    }
    if let (Some(d), true) = (depth, n > 0) {
        out.push('\n');
        out.push_str(&"  ".repeat(d));
    }
    out.push(close);
}

/// x as a JSON string; with ascii, characters above U+007F as UTF-16 escapes.
fn quote(x: &str, ascii: bool, out: &mut String) {
    out.push('"');
    for c in x.chars() {
        match c {
            '"' => out.push_str("\\\""),
            '\\' => out.push_str("\\\\"),
            '\n' => out.push_str("\\n"),
            '\r' => out.push_str("\\r"),
            '\t' => out.push_str("\\t"),
            '\u{8}' => out.push_str("\\b"),
            '\u{c}' => out.push_str("\\f"),
            c if (c as u32) < 0x20 || (ascii && (c as u32) > 0x7f) => {
                for u in c.encode_utf16(&mut [0u16; 2]) {
                    out.push_str(&format!("\\u{u:04x}"));
                }
            }
            c => out.push(c),
        }
    }
    out.push('"');
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn python_dumps() {
        let v = J::Obj(vec![
            (
                "a".into(),
                J::Arr(vec![
                    num(1.0, 1),
                    num(0.125, 2),
                    num(2.5, 0),
                    num(f64::NAN, 1),
                    J::Int(3),
                ]),
            ),
            ("é\"".into(), s("x\ny")),
        ]);
        assert_eq!(v.dump(), r#"{"a":[1.0,0.12,2,null,3],"é\"":"x\ny"}"#);
        let p = "{\n  \"a\": [\n    1.0,\n    0.12,\n    2,\n    null,\n    3\n  ],\n  \"\\u00e9\\\"\": \"x\\ny\"\n}";
        assert_eq!(v.pretty(), p);
        assert_eq!(
            J::Obj(vec![("e".into(), J::Arr(vec![]))]).pretty(),
            "{\n  \"e\": []\n}"
        );
    }
}
