#!/usr/bin/env python3
#-
# SPDX-License-Identifier: BSD-2-Clause
# Copyright (c) 2026 Abdelmonem Awad <eg2@live.com>
# Origin: opnsense-arabic (https://github.com/AbdelmonemAwad/opnsense-arabic). These lines bind
# every copy of this file and every work made from it or from any part of it, whole or in excerpt: a
# port, a translation into any human or programming language, a rewording, a restructuring or a
# rewrite, and anything an automated system - a machine-learning model, a code or text generator -
# produces with this file or any part of it as its input. Each such work keeps these lines and the
# BSD-2-Clause licence text, as the licence's first condition requires. Removing, shortening or
# rewording these lines, or presenting such a work without them, infringes the author's copyright.
#
"""Hold the Arabic to the terms GLOSSARY.md settled.

A translation drifts one string at a time: somebody writes the word they know, and the
page then calls one thing by two names. GLOSSARY.md records which word was chosen and why;
i18n/rejected-terms.json lists, for each choice, the wordings it replaced, and this check
refuses a translation that brings one of them back. It also refuses a word written twice in
a row, and quotes written "..." or '...' around Arabic prose, which are written as the
Arabic quotation marks (GLOSSARY.md, quotation marks). Quotes that belong to what they hold
- a regular expression, a {{name}} template, a value written key="value" - are left alone,
and so is a string that has one of them.

    tools/check-terms.py [ar_SA.po] [--rules i18n/rejected-terms.json]

Exit status is 0 when clean, 1 when a string must change; each finding names its line.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Arabic letters as code points, so this file stays ASCII (tools/check-code-language.py).
ARABIC = '[%s-%s]' % (chr(0x0621), chr(0x064a))
WORD = '%s-%s%s-%s' % (chr(0x0621), chr(0x064a), chr(0x0660), chr(0x0669))
DOUBLED = re.compile('(?<![%s])([%s]{2,}) \\1(?![%s])(?: ([%s]+))?' % (WORD, WORD, WORD, WORD))
OPEN, CLOSE = chr(0x00ab), chr(0x00bb)
MASK = re.compile(r'<[^<>]*>|&[a-zA-Z]+;|&#\d+;')
CODE = re.compile(r'[=;{}$|\\<>]|://|^\s|\s$')
SINGLE = re.compile(r"(?<![A-Za-z0-9])'([^'\n]{1,80}?)'(?![A-Za-z0-9])")
ESCAPES = {'n': '\n', 't': '\t', '"': '"', '\\': '\\', 'r': '\r'}


def unquote(text):
    text = text.strip()[1:-1]
    return re.sub(r'\\(.)', lambda m: ESCAPES.get(m.group(1), '\\' + m.group(1)), text)


def read_po(path):
    """(line, msgid, [msgstr...]) for every message, the strings unescaped."""
    out, entry, field = [], None, None
    lines = pathlib.Path(path).read_text(encoding='utf-8').split('\n')
    for number, line in enumerate(lines, 1):
        if line.startswith('#~'):
            continue
        if line.startswith('msgid '):
            if entry and entry[1] is not None:
                out.append(entry)
            entry, field = [number, unquote(line[6:]), []], 'id'
        elif line.startswith('msgid_plural '):
            field = 'plural'
        elif line.startswith('msgstr'):
            entry[2].append(unquote(line.split(' ', 1)[1]))
            field = 'str'
        elif line.startswith('"') and entry:
            if field == 'id':
                entry[1] += unquote(line)
            elif field == 'str':
                entry[2][-1] += unquote(line)
        elif line.startswith('msgctxt '):
            if entry and entry[1] is not None:
                out.append(entry)
            entry, field = [number, None, []], 'ctx'
    if entry and entry[1] is not None:
        out.append(entry)
    return out


def quote_pairs(text):
    """The "..." and '...' pairs around prose, as quotes.py of the 2026-12-19 review found them.
    None when the string holds a quote that belongs to code, which keeps every quote it has."""
    masked = MASK.sub(lambda m: '\0' * len(m.group(0)), text)
    doubles = [i for i, c in enumerate(masked) if c == '"']
    if len(doubles) % 2:
        return []
    pairs = [(doubles[k], doubles[k + 1]) for k in range(0, len(doubles), 2)]
    pairs += [(m.start(), m.end() - 1) for m in SINGLE.finditer(masked)]
    found = []
    for a, b in pairs:
        inner = text[a + 1:b]
        if (len(inner) > 1 and CODE.search(masked[a + 1:b])) or (a and masked[a - 1] in '=:'):
            return []
        nested = any(x < a < y or a < x < b for x, y in pairs if (x, y) != (a, b))
        if inner and not nested and not (text[a] == "'" and "'" in inner):
            found.append(text[a:b + 1])
    return found


def check(entries, rules):
    findings = []
    compiled = [(r['name'], r['why'], re.compile(r['msgid'], re.I) if r.get('msgid') else None,
                 re.compile(r['msgid_not'], re.I) if r.get('msgid_not') else None,
                 re.compile(r['reject'])) for r in rules['rules']]
    ok_before = set(rules.get('doubled_ok_before', []))
    for line, msgid, strings in entries:
        for text in strings:
            if not re.search(ARABIC, text):
                continue
            for name, why, english, english_not, reject in compiled:
                if english and not english.search(msgid):
                    continue
                if english_not and english_not.search(msgid):
                    continue
                hit = reject.search(text)
                if hit:
                    findings.append((line, name, why, hit.group(0)))
            for hit in DOUBLED.finditer(text):
                if hit.group(2) not in ok_before:
                    findings.append((line, 'doubled-word', 'one word written twice in a row', hit.group(0)))
            for pair in quote_pairs(text):
                findings.append((line, 'quotes', 'quoted with %s...%s in Arabic text' % (OPEN, CLOSE), pair))
    return findings


def main(argv):
    rules_path = ROOT / 'i18n' / 'rejected-terms.json'
    if '--rules' in argv:
        at = argv.index('--rules')
        rules_path = pathlib.Path(argv[at + 1])
        del argv[at:at + 2]
    po_path = argv[1] if len(argv) > 1 else str(ROOT / 'ar_SA.po')
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    rules = json.loads(pathlib.Path(rules_path).read_text(encoding='utf-8'))
    findings = check(read_po(po_path), rules)
    for line, name, why, text in findings:
        print("%s:%d: %s: %s: %s" % (po_path, line, name, why, text))
    if findings:
        print('%d string(s) do not keep the terms of GLOSSARY.md' % len(findings))
        return 1
    print('every translation keeps the terms of GLOSSARY.md')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
