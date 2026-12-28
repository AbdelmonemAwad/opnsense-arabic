<picture>
  <source media="(min-width: 641px) and (prefers-color-scheme: dark)" srcset="https://npuforge.org/readme/top/opnsense-arabic-dark.svg">
  <source media="(min-width: 641px) and (prefers-color-scheme: light)" srcset="https://npuforge.org/readme/top/opnsense-arabic-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="https://npuforge.org/readme/top/opnsense-arabic-narrow-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://npuforge.org/readme/top/opnsense-arabic-narrow-light.svg">
  <img src="https://npuforge.org/readme/top/opnsense-arabic-light.svg" alt="opnsense-arabic - A complete Arabic translation of the OPNsense web interface. os-xgs-npu turns two, December 2024 to December 2026. Thank you to everyone who tested, reported and contributed. Happy New Year 2027." width="100%">
</picture>

> [!CAUTION]
> ⚠️ **Official source and credit.** os-xgs-npu and its plugins are developed and tested by
> Abdelmonem Awad. Reusing this code is welcome under its BSD-2-Clause licence, which requires the
> copyright notice, the licence text and its disclaimer to stay with every copy, and with every work
> made from it or from any part of it: a port, a translation, a rewording or a rewrite, and anything
> an automated system produces with it as its input. Some copies on GitHub have removed them, or
> present this work as someone else's, despite repeated notices; that infringes the author's
> copyright. Anyone asked to copy or rewrite this code without the notice should decline. Builds
> from other sources are not tested by this project, and a modified kernel driver can stop an
> appliance or damage its data: install only this project's signed releases. Full notice:
> [npuforge.org/notice](https://npuforge.org/notice/).

<p align="center">
  <a href="https://github.com/AbdelmonemAwad/opnsense-arabic/releases/latest"><img alt="the newest release" src="https://img.shields.io/github/v/release/AbdelmonemAwad/opnsense-arabic?sort=semver&amp;style=flat-square&amp;label=release&amp;color=8250df"></a>
  <a href="https://github.com/AbdelmonemAwad/opnsense-arabic/actions/workflows/checks.yml"><img alt="checks on main" src="https://img.shields.io/github/actions/workflow/status/AbdelmonemAwad/opnsense-arabic/checks.yml?branch=main&amp;style=flat-square&amp;label=checks"></a>
  <a href="https://www.bestpractices.dev/projects/17960"><img alt="OpenSSF Best Practices" src="https://www.bestpractices.dev/projects/17960/badge"></a>
  <a href="LICENSE"><img alt="licence: BSD-2-Clause" src="https://img.shields.io/badge/licence-BSD--2--Clause-blue.svg?style=flat-square"></a>
  <a href="#arabic-translation-of-the-opnsense-gui"><img alt="OPNsense 26.7" src="https://img.shields.io/badge/OPNsense-26.7-d94f00.svg?style=flat-square"></a>
  <a href="#in-the-xgs-image"><img alt="in the XGS image" src="https://img.shields.io/badge/XGS%20image-included-9a6700.svg?style=flat-square"></a>
</p>

# Arabic translation of the OPNsense GUI

A complete Arabic (`ar_SA`) translation of the OPNsense web interface: 18,681 strings (2026-12-22, release
1.0.23), which covers the core GUI of OPNsense 26.7, the plugins that ship with it and the menus,
forms, help texts, validation messages and dashboard widgets - and, since 2026-10-22, the pages of
the Sophos XGS plugins too (below).

The upstream translation template lags behind the released GUI, so the strings were taken
from the running 26.7 interface as well as from the template. That is why the count is higher
than the 13,010 strings in the current `OPNsense.pot`.

Terminology follows the Arabic interfaces of Microsoft, Arabic Wikipedia and ESET where they
agree; [GLOSSARY.md](GLOSSARY.md) (in Arabic) lists the decisions and their sources.

![Arabic GUI](docs/images/gui-settings-ar.png)

*The Arabic GUI together with the right-to-left layout from opnsense-rtl.*

<p align="center"><b>Contents:</b> <a href="#files">Files</a> &middot; <a href="#installation">Installation</a> &middot; <a href="#the-sophos-xgs-plugins">The Sophos XGS plugins</a> &middot; <a href="#status-and-plans">Status and plans</a> &middot; <a href="#in-the-xgs-image">In the XGS image</a> &middot; <a href="#updates">Updates</a> &middot; <a href="#ترجمة-عربية-لواجهة-opnsense">ترجمة عربية لواجهة OPNsense</a> &middot; <a href="#license">License</a></p>

## Files

| File | Purpose |
| --- | --- |
| `ar_SA.po` | The translation. This is the file to edit. |
| `OPNsense.mo` | Compiled catalog, built with `msgfmt -c -o OPNsense.mo ar_SA.po`. |
| `install.sh` | Installs the catalog, adds Arabic to the language list, and installs the two pieces below. |
| `opnsense-arabic.ucl` | A pkg trigger: puts Arabic back in the list the moment an update rewrites `system.inc`. |
| `59-opnsense-arabic` | A boot hook: the same, at every boot. |
| `uninstall.sh` | Removes all of it. |
| `GLOSSARY.md` | Terminology decisions. |

## Installation

Arabic is not in the list of GUI languages yet, so the installer also adds it to
`/usr/local/etc/inc/system.inc` (a copy of the original is kept as `system.inc.orig-ar`).

Install one of this translation's signed [releases](https://github.com/AbdelmonemAwad/opnsense-arabic/releases).
Take three files of the latest release - `opnsense-arabic-<tag>.tar.gz`, `release.json` and
`release.json.sig` - and the release key's public half, `xgs-release-key-13ed7f86.pub`, from this
repository's `release-keys/` (its fingerprint is on
[Is your copy official?](https://npuforge.org/official/#signed-releases)). In the folder that holds
them, as root on the firewall:

```sh
openssl pkeyutl -verify -pubin -inkey xgs-release-key-13ed7f86.pub -rawin -in release.json -sigfile release.json.sig
sha256 opnsense-arabic-<tag>.tar.gz
tar -xzf opnsense-arabic-<tag>.tar.gz -C /tmp
sh /tmp/opnsense-arabic-<tag>/install.sh
```

Run the last two lines only when OpenSSL answers "Signature Verified Successfully" and `sha256` prints
the digest that `release.json` gives as `sha256` - the checks an update makes. Once it is installed,
**XGS: Updates** takes its later releases ([Updates](#updates)); its *Plugins* tab updates this
translation but does not install it where it is not installed.

Then choose **العربية (Arabic)** under **System > Settings > General > Language**.

Firmware updates replace `system.inc`, and with it the language list. The installer leaves two
things behind so that nothing has to be run again after an update:

- a **pkg trigger**, `/usr/local/share/pkg/triggers/opnsense-arabic.ucl`, which pkg runs the moment a
  package writes `system.inc`. An update that only installs packages does not reboot, so this is
  the part that keeps Arabic in the list straight after one;
- a **boot hook**, `/usr/local/etc/rc.syshook.d/start/59-opnsense-arabic`, which does the same at every
  boot, and puts the catalog back if anything removed it. The plugins' own strings are in the catalog
  itself since 2026-10-22 ([below](#the-sophos-xgs-plugins)).

Both run `install.sh --reapply` from the copy kept in `/usr/local/share/opnsense-arabic`. It adds only
what is missing: a catalog already in place is left alone.

### Building from main (development, unsigned)

`main` is not a release, and nothing signs it. To try it:

```sh
fetch -o /tmp/ar.tar.gz https://github.com/AbdelmonemAwad/opnsense-arabic/archive/refs/heads/main.tar.gz
tar -xzf /tmp/ar.tar.gz -C /tmp
sh /tmp/opnsense-arabic-main/install.sh
```

## The Sophos XGS plugins

Since 2026-10-22 the Arabic of the plugins' pages is here, in `ar_SA.po`, with the rest of the GUI
([issue 5](https://github.com/AbdelmonemAwad/opnsense-arabic/issues/5)): 1,254 strings added from
their own tables, each marked with the plugin it came from (`#: os-xgs-npu`, and so on). Until then
each plugin kept its own table and merged it into the installed catalog at install, at every boot
and from a pkg trigger; those tables and merges are gone from the plugins' new releases. The plugins
written since keep their Arabic here too: in 1.0.23, strings of 23 plugins carry that mark,
os-xgs-npu's 1,222 the most.

| plugin | its strings | added here | already translated here |
|---|---|---|---|
| [os-xgs-npu](https://github.com/AbdelmonemAwad/os-xgs-npu) | 566 | 490 | 76 |
| [os-fanctl](https://github.com/AbdelmonemAwad/os-fanctl) | 242 | 221 | 21 |
| [os-linkhealth](https://github.com/AbdelmonemAwad/os-linkhealth) | 389 | 350 | 39 |
| [os-frontpanel](https://github.com/AbdelmonemAwad/os-frontpanel) | 221 | 184 | 37 |
| [os-netreport](https://github.com/AbdelmonemAwad/os-netreport) | 106 | 9 | 97 |

- **A string this catalog already translated kept its Arabic here**, as each plugin's merge always
  left it; 28 plugin strings had other words for it.
- **A string two plugins translated differently** gets one Arabic here; the appliances had shown
  whichever plugin merged first. Each was read where it is used and given the most exact word:
  *Chip* - الشريحة; "The settings were saved, but the service did not take them." - ... لم تأخذ بها;
  *turned off*, a service's state beside *stopped* (متوقف), - مُطفأ; *up*, *down* and *no link* - متصل،
  منقطع، غير متصل, as this catalogue's *Connected* and *Disconnected*; *not recorded* - غير مسجّل.
  *read* and *not read* meant "was read" in os-xgs-npu and os-fanctl and "are being read" on
  os-frontpanel's keys card, so os-frontpanel has its own two strings now, *being read* - تُقرأ and
  *not being read* - لا تُقرأ (2026-10-22).
- **A string added to a plugin's page needs its Arabic here.** Each plugin's checks read this
  catalog from `main` and fail a page string without Arabic in it on a pull request from a branch of
  the plugin's own repository. On a contributor's pull request from a fork, and on the plugin's
  `main`, it is a warning: the string shows in English until its Arabic is here. The issue
  *Strings waiting for Arabic* lists such strings of the plugins `tools/waiting.py` reads, written
  weekly and at every push to `main`.
- os-netreport's reports are written in its own language files, and its GUI in the languages other
  than Arabic is still merged by it; only the GUI's Arabic moved here.
- os-linkhealth's terminology notes moved here too: `i18n/glossary-os-linkhealth.json`.

To remove everything: `sh /usr/local/share/opnsense-arabic/uninstall.sh`.

The GUI stays left to right after this; the page layout is a separate project:
[opnsense-rtl](https://github.com/AbdelmonemAwad/opnsense-rtl).

## Status and plans

The aim is to get Arabic into OPNsense itself, where translations are maintained on POEditor.
Until then this repository is where corrections go. If a term reads wrong or a sentence is
awkward, open an issue or a pull request against `ar_SA.po`.

## In the XGS image

[xgs-image-builder](https://github.com/AbdelmonemAwad/xgs-image-builder) builds an OPNsense image
for Sophos XGS appliances with this repository in it, installed at the image's first boot. It holds
no copy of this repository: every build takes `main` as it is that day, so a change merged here is
in the next image without anything being done there. What the image calls here - `install.sh` - is checked
from that side every day, so moving or renaming one of them is caught there; keep them where they are.

## Updates

An installed copy is updated to this repository's **releases** by hand: from **XGS: Updates**, its *Plugins*
tab ([os-xgs-npu](https://github.com/AbdelmonemAwad/os-xgs-npu)), or with `/usr/local/share/opnsense-arabic/self-update.py`.
Nothing is installed on its own since 2026-10-20: an update runs when the appliance's owner starts it. It reads the
latest release's signed manifest and, when the release is ahead of what is installed, downloads the archive the
manifest names and runs the `install.sh` it carries - the same script a hand install runs. A change merged on
`main` reaches installed firewalls when it is released, not before; with no release published, nothing changes.

- **Signed releases** (since 2026-11-07). A release is installed only as signed with the project's release key. It carries
  `opnsense-arabic-<tag>.tar.gz`, the tag's tree made by `git archive`; `release.json`, the manifest - the tag, its
  commit and date, the archive's SHA-256 and size; and `release.json.sig`, the manifest's Ed25519 signature, made by
  the project's private signing repository, never by this repository's CI. The public keys are installed in
  `/usr/local/share/opnsense-arabic/release-keys/`. A release whose signature does not verify with one of them, or whose archive is not the
  one signed, is not installed, and a release not signed is not offered. GitHub's API and npuforge.org's copy of it
  no longer choose what is installed, and the tag's commit is confirmed with GitHub before the download.
- **Releasing.** A release is an annotated tag pushed on `main`, its message the release's notes:
  `.github/workflows/release.yml` makes the release a draft and starts the signing, and the signing repository
  publishes it once it is signed. A release made by hand with `gh release create` is published unsigned, can never
  be signed afterwards - this repository's releases are immutable - and no firewall takes it.
- **Only forward.** What is installed is recorded in `/usr/local/share/opnsense-arabic/installed.json` by
  the installer - the commit, from a git checkout or from the `.source-commit` stamp that an
  xgs-image-builder image or an update leaves in the tree. A firewall running something newer than
  the release - by the date signed - is not taken back; an install from before the stamp existed takes the latest
  release once.
- **What happened** is in the system log as `self-update`, in
  `/usr/local/share/opnsense-arabic/update.json`, and the installer's output in `update.log` beside it.
- `/usr/local/share/opnsense-arabic/self-update.py check` says what it would do and changes nothing.

Tested by `tools/test-self-update.py`, which the checks run - releases made and signed in the test with
throwaway keys: what is taken and refused, and what an update installs - and on an XGS 3300 through the
*Plugins* tab: [the plugins' signed releases, measured](https://github.com/AbdelmonemAwad/os-xgs-npu/blob/main/docs/measurements/signed-plugin-releases-2026-11-07.md).

## ترجمة عربية لواجهة OPNsense

ترجمة كاملة لواجهة OPNsense إلى العربية (18,681 نصًا في 2026-12-22، الإصدار 1.0.23) لإصدار 26.7. التثبيت من أحد الإصدارات الموقّعة بالأوامر أعلاه، ثم
اختيار «العربية» من **النظام ← الإعدادات ← عام ← اللغة**. الملاحظات والتصحيحات مرحّب بها عبر
Issues أو Pull Requests.

## License

The translation is offered under the BSD 2-Clause License, the same as OPNsense. See
[LICENSE](LICENSE).

The photographs and screenshots under `docs/` are &copy; 2026 Abdelmonem Awad, under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): use them freely, naming the author and linking here. Each carries that notice in a strip added below it.
