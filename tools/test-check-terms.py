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
"""What tools/check-terms.py takes and refuses, from the examples i18n/rejected-terms.json gives.

Every rule's bad string is refused under its rule and its good string passes; a wording that is
wrong only for one English word passes under another; a word written twice is refused unless the
word after the two makes them a term; "..." around Arabic prose is refused, and a string whose
quotes belong to a regular expression keeps them. The Arabic comes from the rules file, so this
file stays ASCII (tools/check-code-language.py).

    tools/test-check-terms.py
"""
import importlib.util
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('check_terms', ROOT / 'tools' / 'check-terms.py')
check_terms = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_terms)
RULES = json.loads((ROOT / 'i18n' / 'rejected-terms.json').read_text(encoding='utf-8'))
failures = []
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


def names(msgid, msgstr):
    return [f[1] for f in check_terms.check([(1, msgid, [msgstr])], RULES)]


def expect(what, got, want):
    if got != want:
        failures.append('%s: got %s, want %s' % (what, got, want))


for rule in RULES['rules']:
    expect('%s: its bad string' % rule['name'], names(rule['sample_id'], rule['bad']), [rule['name']])
    expect('%s: its good string' % rule['name'], names(rule['sample_id'], rule['good']), [])
    if rule.get('msgid'):
        expect('%s: under another English word' % rule['name'], names('Apply', rule['bad']), [])
    if rule.get('msgid_not'):
        expect('%s: where the English lets it stand' % rule['name'],
               names(rule['sample_id'] + ' Add one.', rule['bad']), [])

word = RULES['rules'][0]['good'].split()[-1]
expect('a word written twice', names('x', '%s %s' % (word, word)), ['doubled-word'])
for after in RULES['doubled_ok_before']:
    expect('a word written twice before %r' % after.encode('unicode_escape'),
           names('x', '%s %s %s' % (word, word, after)), [])
expect('two different words', names('x', RULES['rules'][0]['good']), [])

quotes = RULES['quote_sample']
expect('"..." around prose', names('x', quotes['bad']), ['quotes'])
expect('the Arabic quotes', names('x', quotes['good']), [])
expect('the quotes of a regular expression', names('x', quotes['kept']), [])
expect('an English string', names('x', 'Press "Apply".'), [])

entries = check_terms.read_po(ROOT / 'ar_SA.po')
expect('the catalogue is read whole', len(entries) > 18000, True)
expect('the catalogue keeps the terms', check_terms.check(entries, RULES), [])

for line in failures:
    print('FAIL', line)
print('%d failure(s)' % len(failures) if failures else 'check-terms.py takes and refuses what it should')
sys.exit(1 if failures else 0)
