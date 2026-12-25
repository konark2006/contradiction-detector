"""Z3 checker for small logic encodings of requirements (written by an LLM, see tools/z3_encode.py).

Encoding (JSON):
  sit  what the system does not control: "bool", a list of names, or an int range [lo, hi]
  dec  what the system does / allows, a free choice in EVERY situation: "bool", "int" or a list of names
  req  requirement id -> constraint over those names; "C -> X" = whenever C holds, X holds
Every situation is listed explicitly (no quantifiers); decisions get a fresh variable per situation.
judge(enc, a, b):
  "conflict"   no system satisfies both (each alone is fine, they share a decision variable)
  "dead"       both hold only if the condition of one can never happen
  "compatible" a system satisfies both
  "error"      a requirement is unusable alone, or does not parse (an encoding error, not a verdict)
Only the variables the two requirements use are built, so a large group encoding stays cheap per pair.
Design and hand-checked demo: a scratch study (15 real pairs, all correct when the encoding is right).
"""
import itertools
import re

import z3

MAX_SITUATIONS = 4096

# ---------------------------------------------------------------- tiny expression parser
TOK = re.compile(r"\s*(->|==|!=|<=|>=|[()!&|<>+\-*]|\d+|[A-Za-z_][A-Za-z0-9_]*)")


def tokens(s):
    s = s.strip()
    out, pos = [], 0
    while pos < len(s):
        m = TOK.match(s, pos)
        if not m:
            raise SyntaxError(f"bad token at {s[pos:]!r}")
        out.append(m.group(1))
        pos = m.end()
    return out


class Parser:
    """-> (right assoc) < | < & < ! < comparison < + - < * < atom"""

    def __init__(self, s, env, atoms):
        self.t, self.i, self.env, self.atoms, self.used = tokens(s), 0, env, atoms, set()

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else None

    def eat(self, x=None):
        tok = self.peek()
        if x is not None and tok != x:
            raise SyntaxError(f"expected {x}, got {tok}")
        self.i += 1
        return tok

    def parse(self):
        e = self.imp()
        if self.peek() is not None:
            raise SyntaxError(f"trailing {self.t[self.i:]}")
        return e

    def imp(self):
        a = self.disj()
        if self.peek() == "->":
            self.eat()
            return z3.Implies(a, self.imp())
        return a

    def disj(self):
        a = self.conj()
        while self.peek() == "|":
            self.eat()
            a = z3.Or(a, self.conj())
        return a

    def conj(self):
        a = self.neg()
        while self.peek() == "&":
            self.eat()
            a = z3.And(a, self.neg())
        return a

    def neg(self):
        if self.peek() == "!":
            self.eat()
            return z3.Not(self.neg())
        return self.cmp()

    def cmp(self):
        a = self.add()
        op = self.peek()
        if op in ("==", "!=", "<=", ">=", "<", ">"):
            self.eat()
            b = self.add()
            return {"==": a == b, "!=": a != b, "<=": a <= b, ">=": a >= b, "<": a < b, ">": a > b}[op]
        return a

    def add(self):
        a = self.mul()
        while self.peek() in ("+", "-"):
            op = self.eat()
            b = self.mul()
            a = a + b if op == "+" else a - b
        return a

    def mul(self):
        a = self.atom()
        while self.peek() == "*":
            self.eat()
            a = a * self.atom()
        return a

    def atom(self):
        tok = self.eat()
        if tok == "(":
            e = self.imp()
            self.eat(")")
            return e
        if tok.isdigit():
            return z3.IntVal(int(tok))
        if tok in ("true", "false"):
            return z3.BoolVal(tok == "true")
        if tok in self.env:
            self.used.add(tok)
            return self.env[tok]
        if tok in self.atoms:
            return z3.IntVal(self.atoms[tok])
        raise NameError(f"unknown name {tok!r}")



def domain(t):
    if t == "bool":
        return [False, True]
    if isinstance(t, list) and len(t) == 2 and all(isinstance(x, int) for x in t):
        lo, hi = sorted(t)
        return list(range(lo, min(hi, lo + 20) + 1))
    if isinstance(t, list) and t:
        return [str(x) for x in t]
    raise ValueError(f"bad type {t!r}")


NAME = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")


def names_in(src):
    return set(NAME.findall(src))


class Model:
    """The encoding restricted to the requirements ids (and the variables they use)."""

    def __init__(self, enc, ids):
        sit, dec, req = dict(enc.get("sit") or {}), dict(enc.get("dec") or {}), enc["req"]
        used = set().union(*(names_in(req[i]) for i in ids))
        # lenient, and never in a way that creates a conflict: an unbounded situation value ("int", "string", ...)
        # becomes one free value (a conflict must then hold for every choice of it); an undeclared name becomes a
        # free yes/no decision
        for n, t in list(sit.items()):
            if not (t == "bool" or isinstance(t, list)):
                dec[n] = "int"
                del sit[n]
        for n, t in list(dec.items()):
            if not (t in ("bool", "int") or isinstance(t, list)):
                dec[n] = "int"
        enum_values = {str(v) for t in list(sit.values()) + list(dec.values()) if isinstance(t, list) for v in t}
        for n in used - set(sit) - set(dec) - enum_values - {"true", "false"}:
            dec[n] = "bool"
        sit = {n: t for n, t in sit.items() if n in used}
        dec = {n: t for n, t in dec.items() if n in used}
        self.atoms = {}
        for t in list(sit.values()) + list(dec.values()):
            if isinstance(t, list) and not all(isinstance(x, int) for x in t):
                for v in t:
                    self.atoms.setdefault(str(v), len(self.atoms))
        doms = {n: domain(t) for n, t in sit.items()}
        n_sit = 1
        for d in doms.values():
            n_sit *= len(d)
        if n_sit > MAX_SITUATIONS:
            raise ValueError("too many situations")
        situations = [dict(zip(doms, vals)) for vals in itertools.product(*doms.values())] or [{}]
        envs, self.side = [], []
        free = {n: z3.Int(f"{n}@free") for n, t in dec.items() if n not in (enc.get("dec") or {}) and t == "int"}
        for k, s in enumerate(situations):
            env = {n: (z3.BoolVal(v) if isinstance(v, bool) else z3.IntVal(v if isinstance(v, int) else self.atoms[v]))
                   for n, v in s.items()}
            for n, t in dec.items():
                if n in free:
                    env[n] = free[n]
                elif t == "bool":
                    env[n] = z3.Bool(f"{n}@{k}")
                else:
                    env[n] = z3.Int(f"{n}@{k}")
                    self.side.append(env[n] >= 0 if t == "int" else
                                     z3.Or([env[n] == self.atoms[str(v)] for v in domain(t)]))
            envs.append(env)
        self.cons, self.trig, self.uses = {}, {}, {}
        for rid in ids:
            parts, trig, used_r = [], [], set()
            for env in envs:
                p = Parser(req[rid], env, self.atoms)
                e = p.parse()
                if not z3.is_bool(e):
                    raise TypeError(f"{rid} is not a condition")
                used_r |= p.used
                parts.append(e)
                if z3.is_app_of(e, z3.Z3_OP_IMPLIES):
                    trig.append(e.arg(0))
            self.cons[rid] = z3.And(parts)
            self.uses[rid] = used_r & set(dec)
            if trig:
                self.trig[rid] = z3.Or(trig)

    def check(self, ids, triggers=()):
        s = z3.Solver()
        s.set("timeout", 2000)
        s.add(self.side)
        for rid in ids:
            s.assert_and_track(self.cons[rid], rid)
        for rid in triggers:
            s.assert_and_track(self.trig[rid], f"trigger({rid})")
        return s.check() != z3.unsat


def judge(enc, a, b):
    """-> "conflict" | "dead" | "compatible" | "error" """
    try:
        m = Model(enc, [a, b])
    except Exception:
        return "error"
    for r in (a, b):
        if not m.check([r], [r] if r in m.trig else []):
            return "error"
    if not m.check([a, b]):
        return "conflict" if m.uses[a] & m.uses[b] else "error"
    for r in (a, b):
        if r in m.trig and not m.check([a, b], [r]):
            return "dead"
    return "compatible"
