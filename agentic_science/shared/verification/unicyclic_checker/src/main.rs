//! unicyclic_checker CLI.  See README.md.

use std::collections::{BTreeMap, HashMap, HashSet};
use std::fs::File;
use std::io::{self, BufRead, BufReader, Read, Write};
use std::process::{Command, Stdio};

use unicyclic_checker::*;

const USAGE: &str = "usage:
  unicyclic_checker --n N [--streams a.zst,b.zst,...]... [--streams-from LIST]
                    [--fallbacks a.fallback,...]... [--fallbacks-from LIST]
                    [--report out.json] [--max-examples K]
      Check certificates; JSON report to stdout (or --report); exit 0 = PASS, 1 = FAIL.
      Paths ending in .zst are decompressed with `zstd -dc`; '-' reads stdin.
  unicyclic_checker count [--n N | --from A --to B]
      Print U(n) (A001429) as computed by the checker.
  unicyclic_checker cycle-label --n N
      Print the checker's graceful labeling of C_n (n = 0,3 mod 4).
  unicyclic_checker check-labelings FILE
      For each line '<graph6> TAB <labels>', print 1 if graceful else 0
      (predicate cross-check against the Python reference).
  unicyclic_checker dump-edges FILE
      Decode graph6 lines and print 'n m  i j  i j ...' (parser cross-check).";

struct Report {
    expected: Option<u128>,
    distinct: u64,
    lines_total: u64,
    blank_lines: u64,
    labeled_verified: u64,
    cycle_lines: u64,
    cycle_graph_seen: Option<String>,
    cycle_status: String,
    fail_none_lines: u64,
    resolved_by_fallback: u64,
    resolved_by_cycle_construction: u64,
    fallback_lines: u64,
    fallback_labeled_verified: u64,
    fallback_unresolved_entries: u64,
    orphan_fallbacks: u64,
    errors: BTreeMap<String, u64>,
    examples: Vec<String>,
    max_examples: usize,
    files: Vec<String>,
}

impl Report {
    fn err(&mut self, cat: &str, loc: &str, msg: &str) {
        *self.errors.entry(cat.to_string()).or_insert(0) += 1;
        if self.examples.len() < self.max_examples {
            self.examples.push(format!("[{}] {}: {}", cat, loc, msg));
        }
    }
}

fn jstr(s: &str) -> String {
    let mut o = String::from("\"");
    for c in s.chars() {
        match c {
            '"' => o.push_str("\\\""),
            '\\' => o.push_str("\\\\"),
            '\n' => o.push_str("\\n"),
            '\t' => o.push_str("\\t"),
            '\r' => o.push_str("\\r"),
            c if (c as u32) < 0x20 => o.push_str(&format!("\\u{:04x}", c as u32)),
            c => o.push(c),
        }
    }
    o.push('"');
    o
}

fn split_list(v: &str) -> Vec<String> {
    v.split(',').filter(|s| !s.is_empty()).map(|s| s.to_string()).collect()
}

fn read_list_file(p: &str) -> io::Result<Vec<String>> {
    let s = std::fs::read_to_string(p)?;
    Ok(s.lines().map(|l| l.trim()).filter(|l| !l.is_empty() && !l.starts_with('#')).map(String::from).collect())
}

/// Stream all lines of a (possibly zstd-compressed) file to `f`.
fn for_each_line<F: FnMut(u64, &str)>(path: &str, mut f: F) -> Result<(), String> {
    let mut child = None;
    let reader: Box<dyn Read> = if path == "-" {
        Box::new(io::stdin())
    } else if path.ends_with(".zst") {
        if !std::path::Path::new(path).is_file() {
            return Err(format!("no such file: {}", path));
        }
        let mut c = Command::new("zstd")
            .args(["-dc", "--", path])
            .stdout(Stdio::piped())
            .stderr(Stdio::piped())
            .spawn()
            .map_err(|e| format!("cannot run zstd: {}", e))?;
        let out = c.stdout.take().unwrap();
        child = Some(c);
        Box::new(out)
    } else {
        Box::new(File::open(path).map_err(|e| format!("{}: {}", path, e))?)
    };
    let mut br = BufReader::with_capacity(1 << 20, reader);
    let mut buf = Vec::new();
    let mut lineno = 0u64;
    loop {
        buf.clear();
        let k = br.read_until(b'\n', &mut buf).map_err(|e| format!("{}: read error {}", path, e))?;
        if k == 0 {
            break;
        }
        lineno += 1;
        while matches!(buf.last(), Some(b'\n') | Some(b'\r')) {
            buf.pop();
        }
        match std::str::from_utf8(&buf) {
            Ok(s) => f(lineno, s),
            Err(_) => f(lineno, "\u{0}<non-utf8 line>"),
        }
    }
    if let Some(mut c) = child {
        let st = c.wait().map_err(|e| e.to_string())?;
        if !st.success() {
            let mut e = String::new();
            if let Some(mut se) = c.stderr.take() {
                let _ = se.read_to_string(&mut e);
            }
            return Err(format!("zstd -dc {} failed ({}): {}", path, st, e.trim()));
        }
    }
    Ok(())
}

enum Kind {
    Labeled(String),
    Cycle,
    FailNone(String),
    Unknown,
}

fn split_line(line: &str) -> Result<(Kind, &str), String> {
    let (a, b) = line.split_once('\t').ok_or("no TAB separator")?;
    match a {
        "CYCLE" => Ok((Kind::Cycle, b)),
        "FAIL" | "NONE" => Ok((Kind::FailNone(a.to_string()), b)),
        "UNKNOWN" => Ok((Kind::Unknown, b)),
        _ => Ok((Kind::Labeled(b.to_string()), a)),
    }
}

/// Criterion (a): parse, n vertices, n edges, connected. Returns graph + canon.
fn validate_graph(rep: &mut Report, loc: &str, g6: &str, n: usize) -> Option<(Graph, u128)> {
    let g = match parse_graph6(g6) {
        Ok(g) => g,
        Err(e) => {
            rep.err("parse_error", loc, &format!("{} ({})", e, g6));
            return None;
        }
    };
    if g.n != n {
        rep.err("wrong_vertex_count", loc, &format!("{} has {} vertices, expected {}", g6, g.n, n));
        return None;
    }
    if g.m() != n {
        rep.err("wrong_edge_count", loc, &format!("{} has {} edges, expected {}", g6, g.m(), n));
        return None;
    }
    if !is_connected(&g) {
        rep.err("disconnected", loc, &format!("{} is not connected", g6));
        return None;
    }
    match canon_unicyclic(&g) {
        Ok(k) => Some((g, k)),
        Err(e) => {
            rep.err("canon_error", loc, &format!("{}: {}", g6, e));
            None
        }
    }
}

/// Criterion (c): construct and verify a graceful labeling of this C_n graph.
fn handle_cycle_graph(rep: &mut Report, loc: &str, g6: &str, g: &Graph) -> bool {
    let n = g.n;
    rep.cycle_graph_seen = Some(g6.to_string());
    if n % 4 == 1 || n % 4 == 2 {
        rep.cycle_status = format!("excluded_exception (C_{} with n = {} mod 4, not graceful by Rosa)", n, n % 4);
        return true;
    }
    let order = match cycle_order(g) {
        Ok(o) => o,
        Err(e) => {
            rep.err("cycle_construction_failed", loc, &e);
            return false;
        }
    };
    let lab = cycle_graceful_labels(n).unwrap();
    let mut f = vec![0u64; n];
    for (i, &v) in order.iter().enumerate() {
        f[v] = lab[i];
    }
    match check_graceful(g, &f) {
        Ok(()) => {
            rep.cycle_status = format!(
                "constructed_graceful (checker's own labeling of C_{} verified: {})",
                n,
                f.iter().map(|x| x.to_string()).collect::<Vec<_>>().join(" ")
            );
            true
        }
        Err(e) => {
            rep.err("cycle_construction_failed", loc, &e);
            false
        }
    }
}

fn run_check(args: &[String]) -> i32 {
    let mut n: Option<usize> = None;
    let mut streams = Vec::new();
    let mut fallbacks = Vec::new();
    let mut report_path: Option<String> = None;
    let mut max_examples = 25usize;
    let mut i = 0;
    while i < args.len() {
        let a = args[i].as_str();
        let v = args.get(i + 1).cloned();
        let need = |v: Option<String>| -> String {
            v.unwrap_or_else(|| {
                eprintln!("missing value for {}\n{}", a, USAGE);
                std::process::exit(2)
            })
        };
        match a {
            "--n" => n = need(v).parse().ok(),
            "--streams" => streams.extend(split_list(&need(v))),
            "--fallbacks" => fallbacks.extend(split_list(&need(v))),
            "--streams-from" => match read_list_file(&need(args.get(i + 1).cloned())) {
                Ok(l) => streams.extend(l),
                Err(e) => {
                    eprintln!("{}", e);
                    return 2;
                }
            },
            "--fallbacks-from" => match read_list_file(&need(args.get(i + 1).cloned())) {
                Ok(l) => fallbacks.extend(l),
                Err(e) => {
                    eprintln!("{}", e);
                    return 2;
                }
            },
            "--report" => report_path = Some(need(v)),
            "--max-examples" => max_examples = need(v).parse().unwrap_or(25),
            _ => {
                eprintln!("unknown argument {}\n{}", a, USAGE);
                return 2;
            }
        }
        i += 2;
    }
    let n = match n {
        Some(n) if n >= 3 && n <= 64 => n,
        _ => {
            eprintln!("--n N required with 3 <= N <= 64\n{}", USAGE);
            return 2;
        }
    };
    if streams.is_empty() {
        streams.push("-".into());
    }

    let mut rep = Report {
        expected: unicyclic_count(n),
        distinct: 0,
        lines_total: 0,
        blank_lines: 0,
        labeled_verified: 0,
        cycle_lines: 0,
        cycle_graph_seen: None,
        cycle_status: "C_n not seen".into(),
        fail_none_lines: 0,
        resolved_by_fallback: 0,
        resolved_by_cycle_construction: 0,
        fallback_lines: 0,
        fallback_labeled_verified: 0,
        fallback_unresolved_entries: 0,
        orphan_fallbacks: 0,
        errors: BTreeMap::new(),
        examples: Vec::new(),
        max_examples,
        files: Vec::new(),
    };

    // ---- fallbacks first: canonical form -> verified graceful labeling exists
    let mut fb_ok: HashMap<u128, String> = HashMap::new();
    for p in &fallbacks {
        rep.files.push(format!("fallback:{}", p));
        let r = for_each_line(p, |ln, line| {
            let loc = format!("{}:{}", p, ln);
            if line.is_empty() {
                return;
            }
            rep.fallback_lines += 1;
            let (kind, g6) = match split_line(line) {
                Ok(x) => x,
                Err(e) => {
                    rep.err("fallback_parse_error", &loc, &format!("{}: {:?}", e, line));
                    return;
                }
            };
            let Some((g, key)) = validate_graph(&mut rep, &loc, g6, n) else { return };
            match kind {
                Kind::Labeled(ls) => {
                    let res = parse_labels(&ls).and_then(|f| check_graceful(&g, &f));
                    match res {
                        Ok(()) => {
                            rep.fallback_labeled_verified += 1;
                            fb_ok.entry(key).or_insert_with(|| g6.to_string());
                        }
                        Err(e) => rep.err("fallback_invalid_labeling", &loc, &format!("{}: {}", g6, e)),
                    }
                }
                Kind::FailNone(_) | Kind::Unknown => rep.fallback_unresolved_entries += 1,
                Kind::Cycle => rep.err("fallback_parse_error", &loc, "CYCLE line in fallback file"),
            }
        });
        if let Err(e) = r {
            rep.err("io_error", p, &e);
        }
    }

    // ---- streams
    let mut seen: HashSet<u128> = HashSet::with_capacity(rep.expected.unwrap_or(0).min(1 << 26) as usize);
    let mut used_fb: HashSet<u128> = HashSet::new();
    for p in &streams {
        rep.files.push(format!("stream:{}", p));
        let r = for_each_line(p, |ln, line| {
            let loc = format!("{}:{}", p, ln);
            if line.is_empty() {
                rep.blank_lines += 1;
                return;
            }
            rep.lines_total += 1;
            let (kind, g6) = match split_line(line) {
                Ok(x) => x,
                Err(e) => {
                    rep.err("parse_error", &loc, &format!("{}: {:?}", e, line));
                    return;
                }
            };
            if let Kind::Unknown = kind {
                rep.err("parse_error", &loc, "UNKNOWN tag is only allowed in fallback files");
                return;
            }
            let Some((g, key)) = validate_graph(&mut rep, &loc, g6, n) else { return };
            if !seen.insert(key) {
                rep.err("duplicate_graph", &loc, &format!("{} is isomorphic to an earlier graph", g6));
                return;
            }
            match kind {
                Kind::Labeled(ls) => match parse_labels(&ls).and_then(|f| check_graceful(&g, &f)) {
                    Ok(()) => {
                        rep.labeled_verified += 1;
                        if is_cycle_graph(&g) {
                            rep.cycle_graph_seen = Some(g6.to_string());
                            rep.cycle_status = format!("labeled_in_stream (C_{} labeling verified)", n);
                        }
                    }
                    Err(e) => rep.err("invalid_labeling", &loc, &format!("{}: {}", g6, e)),
                },
                Kind::Cycle => {
                    rep.cycle_lines += 1;
                    if !is_cycle_graph(&g) {
                        rep.err("cycle_line_not_cycle", &loc, &format!("{} is not C_{}", g6, n));
                        return;
                    }
                    handle_cycle_graph(&mut rep, &loc, g6, &g);
                }
                Kind::FailNone(tag) => {
                    rep.fail_none_lines += 1;
                    if fb_ok.contains_key(&key) {
                        rep.resolved_by_fallback += 1;
                        used_fb.insert(key);
                    } else if is_cycle_graph(&g) {
                        // C_n reported as FAIL/NONE: exception, or checker constructs.
                        if handle_cycle_graph(&mut rep, &loc, g6, &g) {
                            rep.resolved_by_cycle_construction += 1;
                        }
                    } else {
                        rep.err("unresolved_fail_none", &loc, &format!("{} {} has no verified fallback labeling", tag, g6));
                    }
                }
                Kind::Unknown => unreachable!(),
            }
        });
        if let Err(e) = r {
            rep.err("io_error", p, &e);
        }
    }
    rep.distinct = seen.len() as u64;
    rep.orphan_fallbacks = fb_ok.keys().filter(|k| !used_fb.contains(k)).count() as u64;

    match rep.expected {
        Some(u) if u == rep.distinct as u128 => {}
        Some(u) => {
            let msg = format!("{} distinct graphs, U({}) = {}", rep.distinct, n, u);
            rep.err("count_mismatch", "total", &msg);
        }
        None => rep.err("count_overflow", "total", "U(n) overflowed u128"),
    }
    if rep.cycle_graph_seen.is_none() {
        rep.err("cycle_missing", "total", &format!("C_{} not present", n));
    }

    let pass = rep.errors.is_empty();
    let exception = n % 4 == 1 || n % 4 == 2;
    let mut o = String::new();
    o.push_str("{\n");
    o.push_str(&format!("  \"checker\": \"unicyclic_checker {}\",\n", env!("CARGO_PKG_VERSION")));
    o.push_str(&format!("  \"n\": {},\n", n));
    o.push_str(&format!("  \"verdict\": {},\n", jstr(if pass { "PASS" } else { "FAIL" })));
    o.push_str(&format!(
        "  \"statement\": {},\n",
        jstr(&if pass {
            if exception {
                format!("every connected unicyclic graph on {} vertices except C_{} (excluded, n = {} mod 4) is graceful", n, n, n % 4)
            } else {
                format!("every connected unicyclic graph on {} vertices (including C_{}) is graceful", n, n)
            }
        } else {
            "NOT established".to_string()
        })
    ));
    o.push_str(&format!("  \"expected_count_U_n\": {},\n", rep.expected.map_or("null".into(), |u| u.to_string())));
    o.push_str(&format!("  \"distinct_graphs\": {},\n", rep.distinct));
    o.push_str(&format!("  \"stream_lines\": {},\n", rep.lines_total));
    o.push_str(&format!("  \"blank_lines_ignored\": {},\n", rep.blank_lines));
    o.push_str(&format!("  \"labeled_verified\": {},\n", rep.labeled_verified));
    o.push_str(&format!("  \"cycle_lines\": {},\n", rep.cycle_lines));
    o.push_str(&format!("  \"cycle_graph\": {},\n", rep.cycle_graph_seen.as_deref().map_or("null".into(), jstr)));
    o.push_str(&format!("  \"cycle_status\": {},\n", jstr(&rep.cycle_status)));
    o.push_str(&format!("  \"excluded_exception\": {},\n", exception));
    o.push_str(&format!("  \"fail_none_lines\": {},\n", rep.fail_none_lines));
    o.push_str(&format!("  \"resolved_by_fallback\": {},\n", rep.resolved_by_fallback));
    o.push_str(&format!("  \"resolved_by_cycle_rule\": {},\n", rep.resolved_by_cycle_construction));
    o.push_str(&format!("  \"fallback_lines\": {},\n", rep.fallback_lines));
    o.push_str(&format!("  \"fallback_labeled_verified\": {},\n", rep.fallback_labeled_verified));
    o.push_str(&format!("  \"fallback_unresolved_entries\": {},\n", rep.fallback_unresolved_entries));
    o.push_str(&format!("  \"orphan_fallback_graphs\": {},\n", rep.orphan_fallbacks));
    o.push_str("  \"errors\": {");
    let es: Vec<String> = rep.errors.iter().map(|(k, v)| format!("{}: {}", jstr(k), v)).collect();
    o.push_str(&es.join(", "));
    o.push_str("},\n");
    o.push_str("  \"error_examples\": [");
    let ex: Vec<String> = rep.examples.iter().map(|s| format!("\n    {}", jstr(s))).collect();
    o.push_str(&ex.join(","));
    o.push_str(if ex.is_empty() { "],\n" } else { "\n  ],\n" });
    o.push_str("  \"files\": [");
    let fs: Vec<String> = rep.files.iter().map(|s| jstr(s)).collect();
    o.push_str(&fs.join(", "));
    o.push_str("]\n}\n");
    match report_path {
        Some(p) => {
            if let Err(e) = std::fs::write(&p, &o) {
                eprintln!("cannot write report {}: {}", p, e);
                return 2;
            }
            eprintln!("n={} verdict={}", n, if pass { "PASS" } else { "FAIL" });
        }
        None => {
            let _ = io::stdout().write_all(o.as_bytes());
        }
    }
    if pass {
        0
    } else {
        1
    }
}

fn main() {
    let args: Vec<String> = std::env::args().skip(1).collect();
    let code = match args.first().map(|s| s.as_str()) {
        Some("count") => {
            let get = |k: &str| args.iter().position(|a| a == k).and_then(|i| args.get(i + 1)).and_then(|v| v.parse::<usize>().ok());
            let (a, b) = match (get("--n"), get("--from"), get("--to")) {
                (Some(n), _, _) => (n, n),
                (None, Some(a), Some(b)) => (a, b),
                _ => (3, 19),
            };
            for n in a.max(3)..=b {
                match unicyclic_count(n) {
                    Some(u) => println!("{}\t{}", n, u),
                    None => println!("{}\toverflow", n),
                }
            }
            0
        }
        Some("cycle-label") => {
            let n = args.iter().position(|a| a == "--n").and_then(|i| args.get(i + 1)).and_then(|v| v.parse::<usize>().ok());
            match n.and_then(cycle_graceful_labels) {
                Some(f) => {
                    let n = f.len();
                    let es: Vec<_> = (0..n).map(|i| (i, (i + 1) % n)).collect();
                    let g = Graph::from_edges(n, &es).unwrap();
                    let ok = check_graceful(&g, &f).is_ok();
                    println!("{}\t{}\tverified={}", encode_graph6(&g), f.iter().map(|x| x.to_string()).collect::<Vec<_>>().join(" "), ok);
                    if ok {
                        0
                    } else {
                        1
                    }
                }
                None => {
                    eprintln!("need --n N with N >= 3, N = 0,3 mod 4");
                    2
                }
            }
        }
        Some("check-labelings") => {
            let Some(p) = args.get(1) else {
                eprintln!("{}", USAGE);
                std::process::exit(2)
            };
            let out = io::stdout();
            let mut out = io::BufWriter::new(out.lock());
            let r = for_each_line(p, |_, line| {
                if line.is_empty() {
                    return;
                }
                let ok = line
                    .split_once('\t')
                    .ok_or_else(|| "no tab".to_string())
                    .and_then(|(g6, ls)| {
                        let g = parse_graph6(g6)?;
                        check_graceful(&g, &parse_labels(ls)?)
                    })
                    .is_ok();
                let _ = writeln!(out, "{}", ok as u8);
            });
            if let Err(e) = r {
                eprintln!("{}", e);
                2
            } else {
                0
            }
        }
        Some("dump-edges") => {
            // one line per graph6 line: "n m  i j  i j ..." (for cross-checking with nauty-showg)
            let Some(p) = args.get(1) else {
                eprintln!("{}", USAGE);
                std::process::exit(2)
            };
            let r = for_each_line(p, |_, line| {
                if line.is_empty() {
                    return;
                }
                match parse_graph6(line.split('\t').next().unwrap()) {
                    Ok(g) => {
                        let mut es = g.edges.clone();
                        es.sort();
                        let e: Vec<String> = es.iter().map(|(a, b)| format!("{} {}", a, b)).collect();
                        println!("{} {}  {}", g.n, g.m(), e.join("  "));
                    }
                    Err(e) => println!("ERR {}", e),
                }
            });
            if let Err(e) = r {
                eprintln!("{}", e);
                2
            } else {
                0
            }
        }
        Some("-h") | Some("--help") | None => {
            println!("{}", USAGE);
            if args.is_empty() {
                2
            } else {
                0
            }
        }
        _ => run_check(&args),
    };
    std::process::exit(code);
}
