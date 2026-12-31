<h1 align="center">Readom for Kindle 10th Gen · Continuation</h1>

<p align="center"><b>Continuing the work started by hbyxabc (小蹦大侠) and zmnqaz: a few comfort fixes on top of the PW4 port.</b><br>
<b>KPW4 only</b> (Kindle Paperwhite 10th generation, 2018; tested on stock firmware 5.18.1.1.1). No other model is supported;
for the Kindle Paperwhite 3 use the original <a href="https://readom.app">readom.app</a>.<br>
All four patches were verified on a real device. No stock partitions or bootloader are touched; you can switch back to Kindle at any time.</p>

<p align="center">
  <a href="#install-this-editionv103-pw4mod-1"><img src="https://img.shields.io/badge/release-v1.0.3--pw4mod--1-1F2937?style=flat-square" alt="Version"></a>
  <a href="#licence"><img src="https://img.shields.io/badge/licence-Apache--2.0%20%2F%20GPL--2.0-blue?style=flat-square" alt="Licence"></a>
  <a href="#what-this-edition-adds"><img src="https://img.shields.io/badge/device-Kindle%20Paperwhite%204-0F766E?style=flat-square" alt="Device"></a>
  <a href="#long-term-maintenance"><img src="https://img.shields.io/badge/status-maintained-15803D?style=flat-square" alt="Status"></a>
</p>

<p align="center">
  <a href="https://github.com/chester1988/kindle_android_readom/releases/tag/v1.0.3-pw4mod-1"><b>Download v1.0.3-pw4mod-1</b></a> ·
  <a href="#install-this-editionv103-pw4mod-1">Install</a> ·
  <a href="#what-this-edition-adds">Four patches</a> ·
  <a href="#before-and-after">Before / after</a> ·
  <a href="CHANGELOG.en.md">Changelog</a> ·
  <a href="https://github.com/chester1988/kindle_android_readom/issues">Report a problem</a> ·
  <a href="README.md">中文</a> ·
  <a href="https://github.com/zmnqaz/kindle_android_readom">Upstream zmnqaz</a>
</p>

> **This is a continuation repository, not the official Readom repository.**
> - **Foundation**: Readom was created by [hbyxabc](https://github.com/hbyxabc/readom) (Bilibili: 小蹦大侠) for the Kindle Paperwhite 3; website [readom.app](https://readom.app).
> - **Port**: [zmnqaz](https://github.com/zmnqaz/kindle_android_readom) ported it to the Kindle Paperwhite 10th generation and released v1.0.3 before stopping updates. This repository is forked directly from his `kpw4` branch.
> - **Continuation**: maintained by [chester1988](https://github.com/chester1988), adding four comfort patches on top of v1.0.3 for long-term use.
>
> Upstream design, code, credits and licences are preserved unchanged; see the original text below and [`THIRD_PARTY.en.md`](THIRD_PARTY.en.md).
> **On a Kindle Paperwhite 3, go to [readom.app](https://readom.app)**; report issues with this continuation here, not to the original author.

## What this edition adds

Every item below was tested on a Kindle Paperwhite 4 (stock firmware `5.18.1.1.1`, Readom `v1.0.3`). All changes live in image files on the Kindle's user drive:

| | Patch | What changed | Verified on device |
|---|---|---|---|
| 01 | **Frontlight really turns off** | `config_screenBrightnessSettingMinimum` 1 → 0; leftmost = `brightness 0` = frontlight off | Off at 0, all 25 levels kept |
| 02 | **Lid sleep / wake** | Enabled `rex_hall` `HALL_INPUT_EVENT`, added kernel patch `0038` to report `SW_LID` | Closing sleeps, opening wakes |
| 03 | **WeRead comment scroll buttons** | Standalone APK `org.readom.commentscrollpad` draws ▲ / ▼ on the comment sheet | Scrolls comments only, no overlap |
| 04 | **25-cell brightness bar** | Shared `ToggleSeekBar` (quick settings + Settings dialog) redrawn as 25 horizontal cells, − on left, + on right | Tap to pick level, no repeat on −/+, 0 = off |

**Power and smoothness**: patch 04 is custom-drawn with no animation and only redraws when the level changes. 10 h 18 min of everyday use (2 h 4 min screen-on) took the battery from 100% to 87%, with no abnormal wakeups or SystemUI crashes.

### Before and after

<p align="center">
  <img src="pw4-mod/screenshots/04-before-settings-dialog.png" width="420" alt="Before: thin slider">
  <img src="pw4-mod/screenshots/04-after-dialog-mid.png" width="420" alt="After: 25-cell bar">
</p>
<p align="center"><sub>Left: before　｜　Right: after (Settings → Display → Brightness)</sub></p>

<p align="center">
  <img src="pw4-mod/screenshots/04-after-qspanel-mid.png" width="420" alt="Quick settings 25-cell bar">
  <img src="pw4-mod/screenshots/comment-scroll-pad-right.png" width="420" alt="Comment scroll buttons">
</p>
<p align="center"><sub>Left: shared by quick settings　｜　Right: ▲ / ▼ on the WeRead comment sheet</sub></p>

## Install this edition (v1.0.3-pw4mod-1)

Download: [`Readom.sh`](https://github.com/chester1988/kindle_android_readom/releases/download/v1.0.3-pw4mod-1/Readom.sh) (16,786,814 bytes, SHA-256 `29bd7334da909fe83501728103004b988a3b3f7eb66c65616a1545d1e9b7b0f3`) ·
[`CommentScrollPad.apk`](https://github.com/chester1988/kindle_android_readom/releases/download/v1.0.3-pw4mod-1/CommentScrollPad.apk) (16,952 bytes, SHA-256 `f4bab81ade695b80702bbe4ab8349eb604cc7932f712953743469ccb8bc588e6`) ·
[`SHA256SUMS`](https://github.com/chester1988/kindle_android_readom/releases/download/v1.0.3-pw4mod-1/SHA256SUMS) · [release page](https://github.com/chester1988/kindle_android_readom/releases/tag/v1.0.3-pw4mod-1).

Tested on stock firmware `5.18.1.1.1`. A first install needs about 2.8 GB free space and at least 40% battery; the 194 MB system package is downloaded by the Kindle itself. Jailbreaking follows the upstream method and is outside the scope of this project.

- **Let an AI assistant do it**: send it the text below.

  ```text
  Please read https://github.com/chester1988/kindle_android_readom#install-this-editionv103-pw4mod-1 and follow it to jailbreak my Kindle 10th generation and install this continuation's Readom.sh.
  Do everything on the computer that you can yourself, then tell me the result; don't turn it into steps for me.
  For anything I have to do on the Kindle, give me one step at a time and wait for my reply.
  ```

- **Step by step**: enable airplane mode, remove update leftovers, temporarily fill free space to block automatic updates → jailbreak with [Sanctuary](https://kindlemodding.org/jailbreaking/Sanctuary/) (or [SpiderCat](https://kindlemodding.org/jailbreaking/SpiderCat/)) → clear the filler, copy this edition's `Readom.sh` into `documents` on the Kindle drive → tap "Readom" in the library. See the [upstream website](https://zmnqaz.github.io/kindle_android_readom/en/#install) for illustrated steps.

- **Optional comment buttons**: install `CommentScrollPad.apk` and enable "Comment scroll buttons" under Android Settings → Accessibility. It is a standalone ordinary APK and does not modify the system image.

**Upgrades and rollback**: no stock partitions, bootloader or `data.img` are touched; upgrading keeps your books, sign-in and apps. Long-press power in Android to reboot into the Kindle system. See [`pw4-mod/README.md`](pw4-mod/README.md) for details.

## How this edition differs from zmnqaz v1.0.3

| | zmnqaz v1.0.3 | This continuation v1.0.3-pw4mod-1 |
|---|---|---|
| Maintenance | Stopped after v1.0.3 (Nov 2026) | Maintained by chester1988, one patch per release |
| Lowest brightness | Still faintly lit | 0 = frontlight completely off |
| Lid behaviour | No lid sleep | Sleep on close, wake on open |
| Comment sheet | Swipe may turn the page | ▲ / ▼ short scroll, never blocks text |
| Brightness control | Thin slider | 25-cell bar, tap to pick, no −/+ repeat |
| Install / rollback | No stock partitions, `data.img` untouched | Unchanged |

## Repository layout

```text
pw4-mod/
├── README.md                 # Patch handbook: internals, files, build chain, verification
├── apps/CommentScrollPad/    # Source of the standalone comment scroll APK
├── patches/                  # 25-cell ToggleSeekBar smali source
├── tools/                    # vdex dequicken, in-place ext4 image patch, deploy helpers
├── docs/                     # Brightness grid debug log and archived upstream issue drafts
└── screenshots/              # Real-device before/after screenshots
```

Each patch is a separate commit so any step can be reverted independently.

## Long-term maintenance

Following the upstream principles: **preserve credits, never touch stock partitions or bootloader, verify on device, keep binaries out of the source tree, one change per commit**. Each future patch gets its own commit, tag and Release with a ready-to-install `Readom.sh`.

---

## Original zmnqaz v1.0.3 README (preserved verbatim)

<h1 align="center">Readom for the Kindle 10th generation</h1>

<p align="center"><b>WeRead on a Kindle Paperwhite 4.</b><br><b>KPW4 only</b> (Kindle Paperwhite 10th generation, 2018; stock firmware 5.18.1 or 5.18.1.1.1, both tested; update an older one to 5.18.1.1.1 first); no other model is supported. For the Kindle Paperwhite 3, use the original, <a href="https://readom.app">readom.app</a>.<br>Readom's Android 8.1, ported to the Kindle Paperwhite 4 (10th generation, 2018). The Kindle's own system stays as it is.</p>

<p align="center">
  <a href="https://github.com/zmnqaz/kindle_android_readom/actions/workflows/tests.yml"><img src="https://github.com/zmnqaz/kindle_android_readom/actions/workflows/tests.yml/badge.svg?branch=kpw4" alt="Tests"></a>
  <a href="#licence"><img src="https://img.shields.io/badge/licence-Apache--2.0%20%2F%20GPL--2.0-blue" alt="Licence: Apache-2.0 / GPL-2.0"></a>
</p>

<p align="center">
  <a href="https://github.com/zmnqaz/kindle_android_readom/releases/tag/v1.0.3">Download v1.0.3</a> ·
  <a href="https://zmnqaz.github.io/kindle_android_readom/en/"><b>Website of this port</b></a> ·
  <a href="https://zmnqaz.github.io/kindle_android_readom/install_pw4.md">Install guide for an AI assistant</a> ·
  <a href="https://github.com/zmnqaz/kindle_android_readom/issues">Report a problem</a> ·
  <a href="README.md">中文</a>
</p>

> **This is not the official Readom repository.** Readom is made by [hbyxabc](https://github.com/hbyxabc/readom) and supports the Kindle Paperwhite 3; its website is [readom.app](https://readom.app).
> This repository is a community fork that ports it to the Kindle 10th generation. Almost all of the system's design and code comes from the original project.
> **On a Kindle Paperwhite 3, go to the original website, [readom.app](https://readom.app)**: downloads, guides and support for the original are there; **for this port, open an issue here, not there.**

## Installing (v1.0.3)

Download: [`Readom.sh`](https://github.com/zmnqaz/kindle_android_readom/releases/download/v1.0.3/Readom.sh) (about 17 MB) · [release page](https://github.com/zmnqaz/kindle_android_readom/releases/tag/v1.0.3). Stock firmware 5.18.1 and 5.18.1.1.1 are supported, both tested; an older one (5.16, 5.17) is updated to 5.18.1.1.1 first. A first install needs 2.8 GB free and at least 40% battery; the 194 MB system package is downloaded by the Kindle itself.

- **Let an AI assistant do it**: send it the text below. It does the computer's part following the [install guide](https://zmnqaz.github.io/kindle_android_readom/install_pw4.md); you plug and unplug the cable and tap on the Kindle.

  ```text
  Please read https://zmnqaz.github.io/kindle_android_readom/install_pw4.md and follow it to jailbreak my Kindle 10th generation and install Readom.
  Do everything on the computer that you can yourself, then tell me the result; don't turn it into steps for me.
  For anything I have to do on the Kindle, give me one step at a time and wait for my reply.
  ```

- **Do it yourself**: airplane mode on, delete leftover updates, fill the drive for now so no update can download → jailbreak with [Sanctuary](https://kindlemodding.org/jailbreaking/Sanctuary/), or [SpiderCat](https://kindlemodding.org/jailbreaking/SpiderCat/) if that fails → delete the filler, copy `Readom.sh` into `documents` on the Kindle drive → tap "Readom" in the library. Step by step on the [website](https://zmnqaz.github.io/kindle_android_readom/en/#install).

The maintainer's Kindle runs stock firmware `5.18.1.1.1` and was jailbroken with Sanctuary's normal steps in November 2026.

## Where it stands

Each of these has run on a real Kindle Paperwhite 4:

| | |
|---|---|
| System | Readom's Android 8.1 (AOSP) on the 10th generation's own 4.1 kernel; screen, touch, front light, power button and battery work |
| WeRead | Tencent's official e-ink edition installs and works, for reading and for listening |
| Bluetooth listening | New in this port: pair Bluetooth headphones and WeRead's audiobooks play through them (A2DP, SBC). The original Readom has no Bluetooth |
| Wi‑Fi and sleep | Wi‑Fi works; the power button puts the Kindle into deep sleep and wakes it, and Wi‑Fi reconnects |
| Page turns | The wrong refresh waveforms on the 10th generation's display driver are fixed |
| Storage | The eMMC errors after repeated sleep and wake are fixed |
| Stock system | No stock partition is written; Android is a pair of image files on the Kindle drive, and you can switch back to the Kindle at any time |

Not done yet:

- **The Kindle must be jailbroken.** Jailbreaking is not part of this project; judge the risk yourself.

## How it differs from the original

| | Original (Kindle Paperwhite 3) | This port (10th generation) |
|---|---|---|
| Kernel | Amazon's GPL source, Linux 3.0.35 | Amazon's GPL source, Linux 4.1.15 (i.MX6SLL); patches in `device/amazon/pw4/porting/kernel/` |
| Handoff | ATAG | Device tree (the stock one with a new `/chosen`) |
| Bluetooth | None | BCM4343 Bluetooth, A2DP headphones |
| `/data` | 1.75 GiB | 2 GiB (the user volume is about 6.3 GB) |
| USB | MTP by default; adb from developer options | MTP and adb together by default; each computer still has to be authorised on the Kindle |
| Jailbreak | WinterBreak2 (5.16.2.1.1) | Sanctuary (5.18.1.1.1), SpiderCat as the fallback |

The device directory is [`device/amazon/pw4/`](device/amazon/pw4/); the porting notes (in Chinese) are in [`device/amazon/pw4/porting/`](device/amazon/pw4/porting/):
[overview](device/amazon/pw4/porting/README.md), [handoff](device/amazon/pw4/porting/handoff.md), [Android side](device/amazon/pw4/porting/android.md), [installer and release build](device/amazon/pw4/porting/release.md).

Branches: `kpw4` is the port's working branch (the default); `main` follows the original project, for merging back later.

<br>

---

<p align="center"><b>Below is the original Readom README (Kindle Paperwhite 3), unchanged.</b><br>Its downloads, install steps and issue links are the original project's and do not apply to the 10th generation.</p>

---

<br>

<h1 align="center">
  <a href="https://readom.app">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="docs/img/wordmark-reverse.svg">
      <img src="docs/img/wordmark.svg" alt="Readom" width="280">
    </picture>
  </a>
</h1>

<p align="center"><b>Wake your Kindle.</b><br>Put Android on your Kindle, and a whole new world of reading lights up.</p>

<br>

<!-- The links go to /releases, not /releases/latest: GitHub's latest means the
     latest full release, so while a version is out as a pre-release it still points
     at the full release before it (and 404s when there is none). The badge asks for
     include_prereleases, so it counts pre-releases too. -->
<p align="center">
  <a href="https://github.com/hbyxabc/readom/releases"><img src="https://img.shields.io/github/v/release/hbyxabc/readom?include_prereleases" alt="Latest release"></a>
  <a href="https://github.com/hbyxabc/readom/actions/workflows/tests.yml"><img src="https://github.com/hbyxabc/readom/actions/workflows/tests.yml/badge.svg" alt="Tests"></a>
  <a href="#licence"><img src="https://img.shields.io/badge/licence-Apache--2.0%20%2F%20GPL--2.0-blue" alt="Licence: Apache-2.0 / GPL-2.0"></a>
</p>

<p align="center">
  <a href="https://readom.app/#pick">Download from the website</a> ·
  <a href="https://readom.app/#guide">Install guide</a> ·
  <a href="https://github.com/hbyxabc/readom/releases">GitHub Releases</a> ·
  <a href="README.md">中文</a>
</p>

<br>

<p align="center"><a href="https://readom.app"><img src="docs/img/hero.jpg" alt="Readom's home screen on a Kindle Paperwhite 3" width="340"></a></p>

<br>

<p align="center">The demo, the download and an illustrated install guide are on the website: <b><a href="https://readom.app">readom.app</a></b><br>For now it runs on the Kindle Paperwhite 3 (7th generation) only, and the Kindle's own system stays. <a href="#other-models">Other models</a> depend on the community.</p>

<br>

## Latest progress

<!-- Update with every release: the version, the release date, what it brought. On release day, replace "not yet released" with the date. -->

| Release | Date | What it brought |
|---|---|---|
| v0.1.0 | 2026‑11‑04 | The first public release: Android 8.1 on the Kindle Paperwhite 3, with WeRead in one tap, the EinkBro browser, the pinyin keyboard and the sleep screen, installed and upgraded on the Kindle itself |

What each release changed, and how far it was verified on the device, is in full in [CHANGELOG.en.md](CHANGELOG.en.md); the website's [changelog](https://readom.app/#log) and [GitHub Releases](https://github.com/hbyxabc/readom/releases) are written from it.

## What Readom is

<img src="docs/img/why.webp" alt="The unicorn blows the dust off an old e-reader in a drawer, and its screen lights up" width="100%">

Readom is an Android system made for the Kindle. It brings Android 8.1 (AOSP) to the Kindle Paperwhite 3, with the refresh, the interface, the keyboard and the way it installs all redone for the e-ink screen and this device's hardware. With it, a Kindle browses the web, installs Android apps and reads in the official e-ink edition of WeRead; the Kindle's own system is still there, a switch away.

The name is Read and Freedom put together: what you read, which app you read it in, and on which device, is up to you.

It started because I wanted to read WeRead, legitimately, on my Kindle, without importing books one by one and without pirated ones. After jailbreaking I tried KOReader with a WeRead plugin, and it was miserable; Tencent makes an e-ink edition, but it needs Android 7.0 or later, and every Android for the Kindle was too old.

So one person, with a few weeks' worth of tokens, brought a full Android system up on a Kindle. I believe that in the age of AI, old devices gathering dust can be useful again, and Readom starts with this Kindle.

## What Readom does

<!-- These three were taken on the device in one run on 2026-11-02, in the same batch as the
     website's ten (the raw PNGs live in readom-site, _lab/shots/reshoot-2026-10-28/). All three
     were converted to the 16 grey levels the panel really shows, with Luma.h and Tone.cpp from
     device/amazon/pw3/epdc/ (readom-site/website/tools/panelise.py), and the two icons in the
     top-left of the status bar that only appear over a cable (download, adb) were blanked.
     To reshoot, follow the shot list on the website side. -->

<p align="center">
  <img src="docs/img/shot-home.webp" width="32%" alt="The Readom home screen: a search box and five icons -- WeRead, Browser, Files, Settings, All apps">
  <img src="docs/img/shot-browser.webp" width="32%" alt="WeRead's web home page open in the browser">
  <img src="docs/img/shot-reader.webp" width="32%" alt="A page of the Analects, chapter Wei Zheng, in WeRead">
</p>

<sub>The WeRead interface and content in these screenshots belong to Tencent and are shown only to demonstrate how it runs on Readom.</sub>

### Features

- **WeRead in one tap**<br>
  once Wi-Fi is on, the system downloads the e-ink edition from Tencent's own address, checks Tencent's signature, and installs it, with no computer involved.

- **A newer way to browse the web**<br>
  EinkBro, an open-source browser made for e-ink, comes installed, and the web engine went from the Chromium 61 that Android 8.1 ships (2017) to Chromium 128 (2024). AOSP later published official builds that still support Android 8, up to Chromium 138 (2025); this release stays on 128.

- **Better first guesses in pinyin**<br>
  rime-ice took the dictionary from 65,000 entries to more than 140,000, and on the same set of 110 test inputs the first candidate went from right 84 times to right 97 times; the layout is redrawn for e-ink.

- **Made for the Kindle's own hardware**<br>
  front light, power key, battery, Wi-Fi and USB file transfer all work; close a magnetic cover and it sleeps, open it and it wakes.

- **Back to the Kindle any time**<br>
  hold the power key and choose "Restart to Kindle"; if the system keeps failing, it goes back to the Kindle on its own, without wiping your data.

- **Sleep screen**<br>
  when the screen turns off, it shows a unicorn reading. It is there first because it is nice to look at, so you'd want to pick the Kindle up every time; it also covers what you were reading, since an e-ink screen keeps its last image with the power off. The theme comes from a line I love: "Reading knows no forbidden zones".

<p align="center"><img src="docs/img/sleep-en.webp" width="300" alt="Sleep screen: a unicorn reading on top of the globe, with books flying around it, under the line &quot;Reading knows no forbidden zones&quot;"></p>

### Performance

- **Apps install over ten times faster**<br>
  apps are compiled differently, and installing a large one like WeRead went from more than twenty minutes to about a minute and a half.

- **Slimmed for 512 MB of memory**<br>
  it starts from AOSP's smallest product configuration with Android Go's low-memory mode on, carries no phone or camera apps, and drops the settings for hardware the device does not have; only Chinese and English fonts are kept, from 173 files and 43 MB down to 37 files and 33 MB, so the font families loaded at every start went from 116 to 15.

- **Upgrades in five minutes**<br>
  an upgrade replaces only the system image, and installed apps and data stay as they are; the first install takes about 15 minutes, each upgrade after it about 5.

### Interface

- **Redrawn for e-ink**<br>
  thin black lines instead of shadows and gradients, no dimming behind dialogs, no animations at all.

- **Pages turn without a black flash**<br>
  pages turn with a refresh that does not flash, and the whole screen is cleared of ghosting only every 20 pages.

- **Whiter, cleaner pages**<br>
  grey levels were set again from reading research and measurements of this panel, and on 11 everyday pages pure white now covers 92% to 100%.

- **What you use is close at hand**<br>
  one home screen holds it, swipe up for all apps, the search box searches the web; one pull down and the front light slider is there.

## Installing Readom

| Requirement | Where to check |
|---|---|
| Kindle Paperwhite 3 (7th generation, 2015) | Settings → Device Options → Device Info |
| Firmware 5.16.2.1.1 | Same place. On an older version, update first as the install guide explains |
| Jailbroken, with a library that can show `.sh` scriptlets | Follow the guide at [kindlemodding.org](https://kindlemodding.org/jailbreaking/); on 5.16.2.1.1, WinterBreak2 first. If it is jailbroken but the library cannot show or run `.sh` items, how to confirm that and where to turn are in the [install guide](docs/install.en.md#does-the-jailbreak-include-sh_integration). Jailbreaking is not part of this project; the risk is yours to judge |
| 2.6 GB free, battery above 40% | Connect it to a computer and look at the Kindle drive |

On the wrong model or firmware, the installer shows E101 and stops without changing any file.

1. Download `Readom.sh` (about 8 MB): the website, [readom.app](https://readom.app/#pick), and [GitHub Releases](https://github.com/hbyxabc/readom/releases) have the same file.

2. Connect the Kindle with a cable, copy the file into the `documents` folder on the Kindle drive, eject, unplug.

3. Tap "Readom" in the Kindle library.

4. Checking, downloading, verifying and writing all happen on the Kindle. A first install takes about 15 minutes, then Android starts on its own.

The installer carries both download addresses, the website's and GitHub's, and tries them in turn. If neither delivers, download the offline package on the computer as well (both places have it) and copy it in with `Readom.sh`.

The website has an illustrated install guide, and a way to have an AI walk you through it: [readom.app/#guide](https://readom.app/#guide). Upgrades, the offline package and error codes are in the [install guide](docs/install.en.md); if "Readom" does not appear in the library after copying, or KUAL stopped working after the install, look there first too: [If Readom is not in the library](docs/install.en.md#if-readom-is-not-in-the-library) and [If KUAL stopped working after the install](docs/install.en.md#if-kual-stopped-working-after-the-install).

### Back to the Kindle, and uninstalling

- **Back to the Kindle**<br>
  hold the power key and choose "Restart to Kindle". To go back to Android, tap "Readom" in the library.

- **If it is stuck**<br>
  hold the power key down until the screen changes (at most about 40 seconds) and you are back on the Kindle, with nothing lost.

- **Uninstall**<br>
  delete the `android` folder and `documents/Readom.sh` from the Kindle drive. The Kindle's system and your books are untouched.

## Other models

Readom has been verified on the Kindle Paperwhite 3 only. The maintainer has only that one, so every other model depends on people who have the device. How far each is from the PW3, going by the kernel source Amazon publishes:

| Model | Where it stands |
|---|---|
| Voyage, Oasis 1 | The same kernel version as the PW3, so the closest: both kernels already build, and the Oasis 1 still lacks a Wi-Fi driver |
| PW4, Oasis 2, Oasis 3, Kindle 10 | One newer kernel (4.1.15) shared by all four. The kernel patches and the handover have to be redone on it, and doing that once serves all four, on better hardware. Nobody has taken it on yet |
| Kindle 8 | Another kernel (3.10.53), and a 600×800 screen the interface has to be laid out again for |
| PW5, PW6, Kindle 11 (2022), Colorsoft, Scribe | MediaTek chips: the display layer has to be rewritten against their driver, which is a new build rather than a port, and not something for the near term |
| PW1, PW2, Kindle 7 | 256 MB of memory or a kernel too old for this Android; not planned |

A few things to say up front:

- **No model has a date.** The number of requests decides which model we look at first, but without a device and someone willing to test on it for the long run, none of them moves.

- **A merged model has a maintainer.** That person has the device, and installs and starts every release on it before it goes out; a release nobody has verified on a model ships no installer for it.

- **Support comes in two tiers.** The PW3 is verified on a device by the project's maintainer; any other model says "community-maintained" and who verifies it on a device.

If you have one of these and are willing to test on it for the long run, open a ["Port" issue](https://github.com/hbyxabc/readom/issues/new?template=port.yml); to bring the work back into this repository, read "Porting to another model" in [CONTRIBUTING](CONTRIBUTING.en.md) first. If you only want to say a model matters to you, a comment on [#3](https://github.com/hbyxabc/readom/issues/3) is enough.

## Building and porting

### How it is built

Readom does not flash anything. The whole system is made of these pieces:

- **Started from the stock system**<br>
  after jailbreaking, the library has a "Readom" entry. Tapping it has the stock kernel load our handover module, which puts the Readom kernel and its boot parameters in memory and jumps to it. No partition is written and the bootloader is untouched, so the stock system is always one restart away.

- **The kernel**<br>
  Amazon's published Kindle GPL source (Linux 3.0.35) with patches that add what Android 8.1 needs -- binder, ashmem, SELinux and more -- and fix the USB, power and display drivers.

- **The system is two image files**<br>
  `system.img` and `data.img` sit on the Kindle drive, and Readom's own start program finds, checks and mounts them at boot.

- **Android 8.1 (AOSP)**<br>
  one device directory, `device/amazon/pw3/`, and a patch series for each AOSP project it changes.

- **The e-ink display**<br>
  there is no GPU, so the interface is composed on the CPU; our own display code decides which area to refresh, with which waveform, and how 16 grey levels map, and drives the i.MX EPDC display controller directly.

- **No device-specific data in the package**<br>
  the panel waveforms, Wi-Fi calibration, MAC and everything else that differs from one device to the next are read from this device's stock system at every start.

- **Installed on the Kindle**<br>
  the installer checks the model and the space, downloads, verifies against SHA-256 and writes the images, and carries on after a power loss.

The build environment and steps are in [CONTRIBUTING.en.md](CONTRIBUTING.en.md), and the design record of each part in [docs/README.en.md](docs/README.en.md).

### Porting to other Kindles

<img src="docs/img/porting.webp" alt="The unicorn lights up a row of e-readers from different years with its horn; the ones further along are still dusty" width="100%">

Readom runs on the PW3 only for now, but most of it does not depend on the model: about two in three kernel patches never touch hardware code, most of the AOSP changes carry over as they are, and the boot handover takes one configuration per model and firmware. Moving to another Kindle means redoing the kernel patches that touch hardware, one boot configuration and one device directory, then measuring everything again on the real device.

How far each model is from the PW3 is under [Other models](#other-models) above; what exactly it takes is in [porting to other models](docs/design/porting-to-other-models.en.md); the rules for bringing a model back into this repository are in "Porting to another model" in [CONTRIBUTING](CONTRIBUTING.en.md).

## Licence

- This project's code and documentation: Apache-2.0; the full text is at the root, in [LICENSE](LICENSE).

- The kernel, its patches, and the whole handover boot chain under `boot/` together with the kernel configuration (`config/android-core.config`): GPL-2.0-only. That is the overview; a few files under `boot/` say otherwise (`boot/handoff/sha256.c`, for one, is public domain).

- File by file, what governs is that file's own SPDX tag and `REUSE.toml` (this repository follows [REUSE](https://reuse.software/); the licence texts are in `LICENSES/`).

- Bundled third-party components (EinkBro, Chromium WebView, the pinyin dictionary and others) keep their own licences, listed in [THIRD_PARTY.en.md](THIRD_PARTY.en.md).

- Neither the repository nor a release contains Amazon's private files (panel waveforms, Wi-Fi calibration, stock private modules). They are read and used only on your own device.

<!-- At release: the SHA-256 fingerprint of the release certificate goes here, for readers to check against. -->

The Readom name and logo belong to this project. Readom is an unofficial project, not affiliated with Amazon, Google or Tencent.

### Thanks

Readom stands on the work of these projects and communities:

- **The system**: [AOSP](https://source.android.com/), Amazon's published Kindle GPL source

- **Browsing and typing**: [EinkBro](https://github.com/plateaukao/einkbro), [Chromium](https://www.chromium.org/), [rime-ice](https://github.com/iDvel/rime-ice) (the pinyin dictionary)

- **Icons and fonts**: [Material Symbols](https://github.com/google/material-design-icons) (the home screen icons), [Noto Emoji](https://github.com/googlefonts/noto-emoji), [LXGW WenKai](https://github.com/lxgw/LxgwWenKai) (the title on the sleep screen)

- **The community**: the [Contributor Covenant](https://www.contributor-covenant.org/), [KindleModding](https://kindlemodding.org/) and the whole Kindle jailbreak community

## Wake up the Kindles gathering dust

<img src="docs/img/star.webp" alt="The unicorn pushes a golden star into a Star button" width="100%">

If Readom made your Kindle useful again, please give it a Star, and tell a friend who has a Kindle.

If you want to join in, here is where to start:

- **Something went wrong while using it**<br>
  check the [known issues](docs/known-issues.en.md) first; if it is not there, open an [Issue](https://github.com/hbyxabc/readom/issues) and include the line from "Settings > About tablet > Build number".

- **An idea or a question**<br>
  bring it to [Discussions](https://github.com/hbyxabc/readom/discussions).

- **You want to change the code**<br>
  pick something from the [Issues](https://github.com/hbyxabc/readom/issues) -- the ones marked `good first issue` are a good start -- read [CONTRIBUTING.en.md](CONTRIBUTING.en.md), and send a Pull Request.

- **You have a different Kindle**<br>
  fork this repository, port it to your device following the [porting notes](docs/design/porting-to-other-models.en.md) and release your own build; once it is stable, you are welcome to bring it back here so more people can use it.

- **Security issues**<br>
  see [SECURITY.en.md](SECURITY.en.md).

Talking and contributing here means following the [code of conduct](CODE_OF_CONDUCT.en.md).
