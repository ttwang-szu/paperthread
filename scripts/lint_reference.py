#!/usr/bin/env python3
"""Lint LaTeX sources for reference-clarity problems (reference.md R3, R4).

Usage: lint_reference.py main.tex [more.tex ...]   (pass files in paper order)

Reports are leads for a human to judge, not errors. \\input is not followed.
"""
import re
import sys
from collections import defaultdict

SKIP_ENVS = r"(equation|align|gather|multline|verbatim|lstlisting|tikzpicture|thebibliography|comment)\*?"
ACRONYM = re.compile(r"(?<![A-Za-z\\])([A-Z][A-Za-z]*[A-Z](?:-[0-9]+)?)(s?)(?![A-Za-z])")
BARE_DEMONSTRATIVE = re.compile(
    r"(?:^|(?<=[.!?;] ))(This|These|That|Those)\s+"
    r"(is|are|was|were|has|have|can|could|will|would|may|might|shows?|means?|leads?|causes?|"
    r"makes?|allows?|enables?|results?|implies|indicates?|suggests?|hurts?|helps?|improves?|reduces?|increases?)\b")
LEADING_PRONOUN = re.compile(r"(?:^|(?<=[.!?;] ))(It|They|Its|Their)\b(?! is (?:shown|observed|known|worth))")
CLAUSE_PRONOUN = re.compile(r"(?:\b(?:and|but|so|then|because|when|which)|,) (it|they|them)\b")


def clean_lines(path):
    """Yield (line_number, text) with comments, math, citations and skipped envs removed."""
    depth = 0
    with open(path, encoding="utf-8", errors="replace") as f:
        lines = f.read().splitlines()
    has_document = any("\\begin{document}" in x for x in lines)
    in_body = not has_document
    for number, line in enumerate(lines, 1):
        line = re.sub(r"(?<!\\)%.*", "", line)
        if "\\begin{document}" in line:
            in_body = True
        depth += len(re.findall(r"\\begin\{" + SKIP_ENVS + r"\}", line))
        ends = len(re.findall(r"\\end\{" + SKIP_ENVS + r"\}", line))
        if in_body and depth == 0:
            line = re.sub(r"\$[^$]*\$|\\\(.*?\\\)", " <math> ", line)
            line = re.sub(r"\\(cite\w*|ref|eqref|[cC]ref|label|url|input|include\w*|begin|end|bibliography\w*)\*?(\[[^\]]*\])*\{[^}]*\}", " ", line)
            yield number, line.replace("~", " ")
        depth = max(0, depth - ends)


def main(paths):
    defined = {}                 # acronym -> location of "(ACR)"
    redefined = []
    uses = defaultdict(list)     # acronym -> locations
    demonstratives, pronouns, clause_pronouns = [], [], []
    for path in paths:
        for number, line in clean_lines(path):
            where = f"{path}:{number}"
            for m in ACRONYM.finditer(line):
                name = m.group(1)
                before, after = line[:m.start()].rstrip(), line[m.end():].lstrip()
                if before.endswith("(") and after.startswith(")"):
                    if name in defined:
                        redefined.append((name, where, defined[name]))
                    else:
                        defined[name] = where
                else:
                    uses[name].append(where)
            text = line.strip()
            for m in BARE_DEMONSTRATIVE.finditer(text):
                demonstratives.append((where, text[m.start():m.start() + 60]))
            for m in LEADING_PRONOUN.finditer(text):
                pronouns.append((where, text[m.start():m.start() + 60]))
            for m in CLAUSE_PRONOUN.finditer(text):
                clause_pronouns.append((where, text[max(0, m.start() - 40):m.end() + 30]))

    def order(location):
        path, number = location.rsplit(":", 1)
        return paths.index(path), int(number)

    print("== Acronyms used but never defined with (ACR) [R3]")
    for name in sorted(set(uses) - set(defined)):
        print(f"  {name}: first at {uses[name][0]}, {len(uses[name])} use(s)")
    print("== Acronyms used before their definition [R3]")
    for name, where in sorted(defined.items()):
        early = [u for u in uses.get(name, []) if order(u) < order(where)]
        if early:
            print(f"  {name}: used at {early[0]}, defined at {where}")
    print("== Acronyms defined but used fewer than 2 more times [R3]")
    for name, where in sorted(defined.items()):
        if len(uses.get(name, [])) < 2:
            print(f"  {name}: defined at {where}, {len(uses.get(name, []))} later use(s)")
    print("== Acronyms defined more than once (fine across abstract/body) [R3]")
    for name, where, first in redefined:
        print(f"  {name}: {first} and {where}")
    print("== This/These/That followed directly by a verb [R4]")
    for where, text in demonstratives:
        print(f"  {where}: {text}")
    print("== Sentences starting with a pronoun [R4]")
    for where, text in pronouns:
        print(f"  {where}: {text}")
    print("== it/they/them inside a sentence [R4]")
    for where, text in clause_pronouns:
        print(f"  {where}: {text}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for stream in (sys.stdout,):
        stream.reconfigure(encoding="utf-8")
    main(sys.argv[1:])
