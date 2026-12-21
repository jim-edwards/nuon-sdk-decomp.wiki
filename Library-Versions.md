# Library versions

Which version of each library each SDK release shipped. Versions come from
three places: VM Labs' `LibraryUpdates*.html` notes for 0.82 to 0.86.2,
the version strings compiled into the libraries we have (`libmml2d version
2.28`, `newlib version 1.7.0 nuon version 13`, CVS `$Id$` lines), and, for
the May 2001 build, the same strings inside the games.

![Library versions in each SDK release](https://raw.githubusercontent.com/wiki/jim-edwards/nuon-sdk-decomp/images/library-versions.svg)

A blank, dashed cell means the release notes don't say and we have no copy
to look at; the library may well have been there.

## What each surviving SDK contains

| Library | What it is | Feb 2000 | 0.86.2 | Release 1 | Release 2 | cubanismo/nuon-sdk |
|---|---|:-:|:-:|:-:|:-:|:-:|
| `libc`, `libc_p`, `libg`, `libg_p` | newlib 1.7.0, VM Labs' port (`_p`: profiling) | nuon 6 | nuon 12 | nuon 13 (same) | nuon 13 | Release 2's |
| `libm`, `libm_p` | newlib 1.7.0's maths library | ✓ | ✓ | ✓ (same) | ✓ | Release 2's |
| `libgcc` | gcc runtime, VM Labs' float and division code, C++ runtime | egcs | setjmp EH | DWARF 2 EH (same) | DWARF 2 EH | Release 2's |
| `libio`, `libiostream`, `libstdc++` | gcc 2.95's C++ libraries | `libstdc++` (egcs) | ✓ (damaged copies) | ✓ (same) | ✓ | Release 2's |
| `crt0`, `crt0p`, `gcrt0`, `gcrt0p`, `crtend` | start-up code with BIOS patches | `crt0`, `crt0l`, `gcrt0`, `gcrt0l`, `crtend` (no patches) | crtcore 1.24 | crtcore 1.27 (same) | crtcore 1.27 | Release 2's |
| `librombios` | BIOS calls | 0.62 | 1.04.00.86 | 3.0.0.87 | 3.0.0.88 | Release 2's |
| `libpe` | presentation engine (player) calls | — | 1.04.00.86 | < 3.0.0.88 | 3.0.0.88 | Release 2's |
| `libmutil` | MPE, DMA, video and misc. utilities | 1.25 | 1.31 | 1.31 | 1.31 | Release 2's |
| `libmml2d` | 2D graphics (Merlin Media Library) | 2.08 | 2.24 | 2.27 | 2.28 | Release 2's |
| `libmltxt` | text rendering | 2.3 | 2.4 | 2.4 | 2.4 | Release 2's |
| `libmml3d` | 3D graphics | 1.08 | 1.09 | 1.10 | 1.10 | Release 2's |
| `libmgl` | mGL, OpenGL-style 3D | 0.72 | 0.86 | 0.87 | 0.87 | **0.86.2's** |
| `libjpeg` | IJG libjpeg 6a | ✓ | ✓ | ✓ | ✓ (rebuilt) | **0.86.2's** |
| `libm3dl` | Miracle Designs' 3D library | 2.98 | 3.05 | 3.05 (same) | 3.05 (same file) | Release 2's |
| `libnise` | NISE sound engine | 0.95 | 1.52 | 1.552 | 1.552 | Release 2's |
| `libsynth` | MIDI synth | 1.2 (24 Feb 2000) | 1.4 (6 Jun 2001) | 1.43 (15 Oct 2001) | 1.43 (10 Dec 2001) | libsynth2 |
| `libmovie` | movie playback | — | ✓ | ✓ | ✓ | Release 2's |
| `libImpulse`, `libImpulseEffects`, `libNuonImpulse` (+ `Debug`) | Impulse 2D engine / AlphaMask 2.2 | — | ✓ | — | — | 0.86.2's |
| `libAGL`, `libAGLEffects`, `libNuonAGL` | AGL, Impulse's successor | — | — | 1.15 | 1.15 | Release 2's |
| `libsprite` | sprite library | — | — | — | ✓ | Release 2's |
| `libterm` | terminal emulator | — | — | ✓ | ✓ | Release 2's |
| `libsprite2` | DragonShadow's sprite library | — | — | — | — | community |
| `libcdn50x` | N50x CD reading | — | — | — | — | community |

Release 1's "(same)" libraries are byte for byte Release 2's; the others
Release 2 reassembled with its newer llama.

The February 2000 SDK also has libraries that later went: `libbios` (0.62,
with `libbios3` for MPE 3 and 0.60 "reference" and "samsung" builds),
`libmaud1` 1.04 and `libmaud2` 1.25 (audio before NISE), `libmpeg` and
`libg2c`. Release 2's `profil2.o` (in `libc`) is already in it, byte for
byte.

**Source shipped** (`lib/src`): February 2000 has the start-up code
(`crtcore.s`), libjpeg (IJG's zip), libm3dl from August 1999 (with its
inner loops), libmgl, libmml2d (with libmltxt and the MRP library),
libmml3d and libmutil; its compiler rebuilds libmutil's C byte for byte
from it, and 6 of libmml2d's 13 C files. 0.86.2 has libjpeg, libm3dl (version 3.02
of 29 March 2000, though the library is 3.05), libmgl, libmml2d with
libmltxt and the MRP library, libmml3d and libmutil. Release 1 and 2 have
the same less libm3dl, Release 1's MML2D at its 2.27.

## Library by library

### newlib (`libc`, `libm`)

VM Labs' port of newlib 1.7.0 reports a "nuon version" in `libc`:

| nuon version | SDK | Changes |
|---|---|---|
| 6 | February 2000 | |
| — | 0.831 | fixes opening many files |
| 10 | 0.85 beta | rebuilt with gcc 2.95.2; fixes `rc1` corruption in `HALCommHandler`; `_VidNotchFilter`; `gettimeofday` fix; faster `memcpy`, `memmove`, `bcopy` |
| 11 | 0.85 | `memmove` fix |
| ? | May 2001 | newlib 1.7.0's own `memset` (later releases took `memset` and `bsearch` from a later newlib) |
| 12 | 0.86.2 | "updated for MGCC 2.95.3" |
| 13 | Release 1, Release 2 | rebuilt with the August compiler; `vfprintf` and `vfiprintf` changed by VM Labs |

### libgcc

| SDK | Notes |
|---|---|
| 0.85 beta, 0.85 | gcc 2.95.2 |
| May 2001 | C++ exceptions with setjmp/longjmp; gcc 2.95.2's `exception.cc` |
| 0.86.2 | the same: setjmp exceptions, 2.95.2's `exception.cc`, built with the Linux tools |
| Release 1, 2 | gcc 2.95.3, DWARF 2 unwinding (needs a frame pointer: no `-fomit-frame-pointer` with exceptions) |

### crt0 and the BIOS patches

`crt0.o` is linked from `crtcore.s`, `patch.s` (code patched into the
player's BIOS, HAL and presentation engine) and `c_patches.c`.

| SDK | `crtcore.s` | `c_patches.c` | `patch.s` | Notes |
|---|---|---|---|---|
| 0.831 | | | | forces the comm section to exist |
| 0.84 | | | | patches the nuon57 audio streaming problem |
| 0.85 | | | | CVS tags compiled in from here on |
| May 2001 (SI-XL) | 1.24 (3 May) | 1.12.2.5 (5 May) | 1.24.2.6 (5 May) | branch revisions |
| May 2001 (IS3) | 1.24 (3 May) | 1.12.2.5 (5 May) | 1.27 (18 May) | |
| 0.86.2 | 1.24 | 1.14 (5 Jun) | 1.31 (5 Jun) | Extiva2 patch; `crt0l.o` and `gcrt0l.o` removed |
| Release 1, 2 | 1.27 (22 Aug) | 1.21 (9 Jul) | 1.43 (8 Oct) | the same objects |

### NISE (`libnise`), the sound engine

The NISE version string is the best clock we have for games, since every
game that plays sound links it.

| Version | Where |
|---|---|
| 0.95 | SDK of February 2000 |
| 1.01 | Ballistic |
| 1.02 | Crayon Shin-chan 3 |
| 1.4 | Tempest 3000 |
| 1.41 | Freefall 3050 A.D., Merlin Racing |
| 1.51 | SDK 0.84, 0.85 beta (`PCMPause`) |
| 1.52 | SDK 0.85 (`AUDIOScale`), 0.86.2 |
| 1.54 | May 2001 build: Space Invaders XL, Iron Soldier 3 |
| 1.552 | Release 1, Release 2 |

NISE 1.54 is newer than 0.86.2's 1.52, another sign that the May 2001
build came from a separate branch.

### Graphics: libmml2d, libmltxt, libmgl, libmml3d

| SDK | libmml2d | libmltxt | libmgl | libmml3d |
|---|---|---|---|---|
| February 2000 | 2.08 | 2.3 | 0.72 (2 Feb 2000) | 1.08 |
| 0.82 | changes for mGL | changes for mGL | major upgrade | |
| 0.831 | 2.21: 32 to 16-bit `movepixdirect`; colour-safe functions | 2.4: glyphs on the baseline | .83 | |
| 0.84 | 2.22: downward scrolling | | .84 | 1.09: no longer uses the mini-BIOS |
| 0.85 beta | 2.23: fixed-point safe colours; `mmlCustomSafeColorLimits` | | | |
| 0.85 | 2.24: 8-bit `m2dReadPixels`/`m2dWritePixels`; needs `-lmutil` | | | |
| 0.86.2 | 2.24 | 2.4 | 0.86 | 1.09 |
| Release 1 | 2.27 | 2.4 | 0.87 | 1.10 |
| Release 2 | 2.28: lines and ovals removed | 2.4 | 0.87 | 1.10 |

### libm3dl

Miracle Designs' 3D library. The February 2000 SDK has version 2.98
(`[02.16.2000]`). Every release from 0.84 to Release 2 ships
version 3.05 (the string says `[09.12.2000]`; VM Labs' notes read it as
12 September 2000), and Release 2's file is 0.86.2's. Its assembly was
built with a llama older than 0.84's, and its C with a compiler that
calls functions through registers, as the egcs-based `mgcc` did (see
[Toolchains](Toolchains#telling-compilers-apart)). The source shipped with
0.86.2 is the older 3.02.

### BIOS and player: librombios, libpe

| SDK | librombios | libpe |
|---|---|---|
| February 2000 | 0.62 (with `libbios` 0.62 for a BIOS in RAM) | — |
| 0.831 | no longer corrupts `r15`; second-layer DVD reads; 2k 2-way data cache | same fixes |
| 0.85 beta | 1.03.15.00: `_VidSetOutputType` | |
| 0.85 | 1.03.16.00: `_LoadDefaultSystemSettings` | `API_HostPutString` |
| 0.86.2 | 1.04.00.86: `_CacheConfig(-1)` flushes | 1.04.00.86 |
| Release 1 | 3.0.0.87 | before 3.0.0.88 |
| Release 2 | 3.0.0.88 | 3.0.0.88 |

### libmutil

| SDK | Version | Notes |
|---|---|---|
| February 2000 | 1.25 | rebuilds byte for byte from its `lib/src` |
| 0.84 | 1.27 | `CopyToMPE` uses the BIOS `_MPELoad` |
| 0.85 beta | 1.29 | `_mpedma` functions use `_DMALinear` |
| 0.86.2 | 1.31 | `FixRecip` |
| Release 1 | 1.31 | |
| Release 2 | 1.31 | reassembled |

### Libraries that came and went

| Library | Life |
|---|---|
| `libbios` | 1998 to 0.85 beta, replaced by `librombios` |
| `libmaud1`, `libmaud2` | 1998 audio libraries, before NISE |
| `libHALs` | removed in 0.84 (use `HAL/export/lib`) |
| `libg2c` | Fortran runtime, removed in 0.85 beta |
| `libmrp` | listed in 0.82 |
| Impulse | added in 0.82; AlphaMask 2.2 rewrite in 0.86.2; replaced by AGL in Release 2 |
| `libsprite` | new in Release 2 (not in Release 1) |
