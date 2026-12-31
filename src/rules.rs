//! `mma rules`: the name-key, organisation and PED rules served to the Python staging.
//!
//! Each input line is one JSON query, answered by one JSON line:
//! `["k", name, compact]` gives the alias-applied name key;
//! `["o", label, day]` gives the canonical organisation, `day` days since 1970-01-01 or null;
//! `["p", details, fighter_a, fighter_b]` gives `[ped, fighter]`.

use std::io::{BufRead, Write};
use std::path::Path;

use serde_json::{json, Value};

use crate::bouts::{ped_fighter, ped_text};
use crate::error::Error;
use crate::names::Names;
use crate::orgs::Rules;

fn answer(names: &Names, orgs: &Rules, q: &Value) -> Option<Value> {
    let s = |i: usize| q.get(i).and_then(Value::as_str);
    Some(match s(0)? {
        "k" => json!(names.key(s(1)?, q.get(2)?.as_bool()?)),
        "o" => json!(orgs.normalize(s(1)?, q.get(2)?.as_f64(), false).0),
        "p" => {
            let (text, a, b) = (s(1)?, s(2)?, s(3)?);
            let ped = ped_text(text);
            json!([
                ped,
                if ped {
                    ped_fighter(text, a, b)
                } else {
                    String::new()
                }
            ])
        }
        _ => return None,
    })
}

pub fn serve(root: &Path, input: impl BufRead, mut out: impl Write) -> Result<(), Error> {
    let (names, orgs) = (Names::load(root)?, Rules::load(root)?);
    let io = |e: std::io::Error| Error::at("mma rules", e);
    for line in input.lines() {
        let line = line.map_err(io)?;
        let a = serde_json::from_str(&line)
            .ok()
            .and_then(|q| answer(&names, &orgs, &q))
            .ok_or_else(|| Error::at("mma rules", format!("bad query: {line}")))?;
        writeln!(out, "{a}").map_err(io)?;
        out.flush().map_err(io)?;
    }
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    /// Queries of each kind are answered in order; a bad query is named.
    #[test]
    fn queries() {
        let root = Path::new(env!("CARGO_MANIFEST_DIR"));
        let input = concat!(
            "[\"k\",\"Francisco Figueredo\",false]\n",
            "[\"k\",\"José Aldo (sherdog:1)\",true]\n",
            "[\"o\",\"UFC 300\",19828]\n",
            "[\"p\",\"Overturned after Jones failed drug test\",\"Jon Jones\",\"Daniel Cormier\"]\n",
            "[\"p\",\"Decision\",\"a\",\"b\"]\n",
        );
        let mut out = Vec::new();
        serve(root, input.as_bytes(), &mut out).unwrap();
        let got: Vec<Value> = String::from_utf8(out)
            .unwrap()
            .lines()
            .map(|l| serde_json::from_str(l).unwrap())
            .collect();
        assert_eq!(
            got,
            [
                json!("francisco figueiredo"),
                json!("josealdo"),
                json!("UFC"),
                json!([true, "Jon Jones"]),
                json!([false, ""]),
            ]
        );
        let e = serve(root, "[\"x\"]\n".as_bytes(), Vec::new())
            .err()
            .unwrap();
        assert!(e.0.contains("bad query"), "{e}");
    }
}
