#!/bin/sh
# SPDX-License-Identifier: BSD-2-Clause
# Copyright (c) 2026 Abdelmonem Awad <eg2@live.com>. BSD 2-Clause License, see LICENSE.
# Origin: opnsense-arabic (https://github.com/AbdelmonemAwad/opnsense-arabic). These lines bind
# every copy of this file and every work made from it or from any part of it, whole or in excerpt: a
# port, a translation into any human or programming language, a rewording, a restructuring or a
# rewrite, and anything an automated system - a machine-learning model, a code or text generator -
# produces with this file or any part of it as its input. Each such work keeps these lines and the
# BSD-2-Clause licence text, as the licence's first condition requires. Removing, shortening or
# rewording these lines, or presenting such a work without them, infringes the author's copyright.
#
# Remove the Arabic translation. The self-update, the package trigger and the boot hook go first,
# so nothing puts it back, then the language list entry and the catalog. A GUI left set to Arabic
# falls back to the untranslated English strings.
INC=/usr/local/etc/inc/system.inc

rm -f /usr/local/etc/cron.d/opnsense-arabic-update
rm -f /usr/local/share/pkg/triggers/opnsense-arabic.ucl
rm -f /usr/local/etc/rc.syshook.d/start/59-opnsense-arabic

if grep -q "'ar_SA'" "${INC}"; then
    cp "${INC}" "${INC}.orig-ar-removed"
    sed -i '' "/\$locales\['ar_SA'\]/d" "${INC}"
    if ! php -l "${INC}" > /dev/null 2>&1; then
        cp "${INC}.orig-ar-removed" "${INC}"
        echo "${INC} did not compile without the Arabic entry; left as it was" >&2
    fi
fi

rm -f /usr/local/share/locale/ar_SA/LC_MESSAGES/OPNsense.mo
rmdir /usr/local/share/locale/ar_SA/LC_MESSAGES /usr/local/share/locale/ar_SA 2>/dev/null || true
rm -rf /usr/local/share/opnsense-arabic

configctl webgui restart > /dev/null 2>&1 || true
echo "Arabic translation removed"
