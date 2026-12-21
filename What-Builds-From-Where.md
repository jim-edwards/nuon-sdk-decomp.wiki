# What builds from where

For each SDK library: the source nuon-sdk-decomp rebuilds it from, the
tools, and how much of it comes out byte for byte. The targets are
**Release 2** and **Release 1** (whose libraries we compare against member by
member) and
the **May 2001 build** (which we can only compare against what the games
linked).

## The build

```mermaid
flowchart LR
    up["<b>Upstream</b><br/>newlib 1.7.0<br/>gcc 2.95.3, 2.95.2"]
    ours["<b>Written here</b> (src/)<br/>VM Labs' assembly from disassembly,<br/>decompiled C, target headers"]
    vm["<b>VM Labs' shipped source</b><br/>SDK lib/src: jpeg, mgl,<br/>mml2d, mltxt, mml3d, mutil"]
    win["<b>Release 2 Windows tools</b><br/>cc1 Aug 2001, llama 2.84<br/>(under Wine)"]
    lin["<b>0.86.2 Linux tools</b><br/>cc1 Mar 2001, llama 2.80"]
    may["<b>May 2001 emulation</b><br/>patched cc1 +<br/>fixup-may2001.py"]
    r2[("Release 2<br/>libraries")]
    g[("Space Invaders XL,<br/>Iron Soldier 3")]
    vm --> win
    up & ours --> win
    up & ours --> lin
    up & ours --> may
    win --> r2
    lin --> g
    may --> g
```

Every source can go through any of the tools; which set of tools builds
which library is in each configuration and each game's Makefile.

`tools/nuon-libmatch.py` does the rebuilding: one configuration per
library in `libs/`, `--variant may2001` for the May 2001 sources in
`src/<library>-may2001`, `--fixup` and a patched `--sdk` for the May 2001
compiler.

## Release 2, library by library

Every member of every library now has source. "Members" are the objects in
the archive. **match**: identical; **pad**: identical but for junk the VM
Labs tools left in alignment padding; **flag**: identical but for one
section flag, from instructions our llama encodes differently and the
source writes as raw words. "Identical file" is the whole archive, debugging
information included (`make exact`, below).

| Library | Members | Exact (match + pad + flag) | Identical file | Source | Not yet |
|---|---:|---|---|---|---|
| libm, libm_p | 162 | 🟩 162 | ✅ | newlib 1.7.0 | — |
| libmgl | 23 | 🟩 23 | ✅ | VM Labs' source | — |
| libjpeg | 47 | 🟩 47 | ✅ | VM Labs' source | — |
| libmml2d | 62 | 🟩 62 | ✅ | VM Labs' source | — |
| libmutil | 15 | 🟩 15 | ✅ | VM Labs' source | — |
| crtend.o | 1 | 🟩 1 | ✅ | `src/crt` | — |
| libgcc | 77 | 🟩 77 | 55 of 77 objects | gcc 2.95.3, VM Labs' assembly (`src/libgcc/asm`), target headers (`src/libgcc/config`) | the assembly's objects keep its named registers (`sdiv%Numer`) as symbols |
| libio | 49 | 🟩 49 | 41 of 49 | gcc 2.95.3 | — |
| libiostream | 57 | 🟩 57 | 47 of 57 | gcc 2.95.3 | — |
| libstdc++ | 74 | 🟩 74 | 63 of 74 | gcc 2.95.3 | — |
| libmml3d | 11 | 🟩 11 | 10 of 11 | VM Labs' source | — |
| librombios | 6 | 🟩 6 | — | `src/librombios` | built with `-g` |
| crt0, gcrt0, crt0p, gcrt0p | 4 | 🟩 4 | — | `src/crt/crt0.s`: one source for all four | `c_patches.c` is there as its compiled code, not yet C |
| libc, libc_p | 244 | 🟩 243 | 230 of 244 | newlib 1.7.0, VM Labs' C and assembly in `src/libc` | `profil2` (an older compiler) |
| libpe | 17 | 🟨 14 | — | `src/libpe`: its assembly and all its C++ (`dvd.h` reconstructs the classes, with the names their debugging information gives) | `TM`'s `operator=`, `tmVar`, three functions of `ESU_NV_PCK`; built with `-g` |
| libsynth | 6 | 🟨 5 | — | `src/libsynth`: its assembly, `synthapi.c`, `audioapi1.c`, the General MIDI player | the synthesizer's MPE program (`synth.cof`) |
| libsprite | 5 | 🟨 3 | — | `src/libsprite`: comm handler, `libsprite.c` (byte for byte), `queue.c`, `tga2.c` | `QInitMem`, `ReadTGA` (a compiler with 32-bit alignment) |
| libm3dl | 42 | 🟨 41 | — | `src/libm3dl`: assembly from disassembly, and its C (built with the February 2000 SDK's compiler; `ani` and `testcube` without optimization) | `setup`: written from the object, close (one store's scheduling, a range tested twice) |
| libnise | 4 | 🟨 3 | — | `src/libnise` (decompiled) | NISElib: 46 of 47 functions |
| libAGLEffects | 17 | 🟨 11 | — | `src/libAGLEffects` (AlphaMask's AGL, C++) | 6 near misses (222 of 249 functions match) |
| libAGL | 105 | 🟨 57 | — | `src/libAGL`, and T2K in `src/t2k` | 48 near misses (1,539 of 1,989 functions match) |
| libNuonAGL | 6 | 🟨 3 | — | `src/libNuonAGL` | 3 near misses (101 of 138 functions match) |
| libmltxt | 19 | 🟨 7 | — | VM Labs' source; T2K in `src/t2k` | T2K: a compiler we don't have (every call through a register) |
| libmovie, libterm | 3 | 🟨 1 | — | `playClip.c`, `termemu.c`, libterm's font | register allocation still differs |

The current numbers are always in
[`docs/status.md`](https://github.com/jim-edwards/nuon-sdk-decomp/blob/main/docs/status.md)
(`make status`) and
[`docs/exact.md`](https://github.com/jim-edwards/nuon-sdk-decomp/blob/main/docs/exact.md)
(`make exact`).

### Identical files

`make exact` puts each rebuilt library together as the SDK's archive and
compares the files whole: debugging information, symbol tables and file
headers too, which `make status` doesn't look at. A few bytes can't come
from any build, so they are taken from your own SDK: the padding junk, the
archive's member dates and modes, and, for an object built without `-g`,
the name llama recorded for the file it assembled, which was the
compiler's temporary file (`/tmp/cceLA2xM.s`), named at random. With those,
seven files come out byte for byte the SDK's: libm, libm_p, libjpeg,
libmgl, libmml2d, libmutil and `crtend.o`. What keeps the others apart is
mostly debugging information: libpe, librombios and libsynth were built
with `-g`, and VM Labs' assembly went through the C preprocessor with
named registers.

## Release 1, library by library

Release 1 shares Release 2's compilers and much of its library code, so
the same sources rebuild it, with its own llama 2.83 in place of 2.84
(`make status-release1`, written to
[`docs/status-release1.md`](https://github.com/jim-edwards/nuon-sdk-decomp/blob/main/docs/status-release1.md)).
Every Release 1 member has source too.

| Libraries | Against Release 1 | Why |
|---|---|---|
| libc, libm, libgcc, libio, libiostream, libstdc++, libm3dl, start-up objects | same as Release 2 | the same files |
| libjpeg, libmgl, libpe, libAGLEffects, libNuonAGL, libnise, libterm, libmovie | as Release 2 | rebuilt for Release 1 from the same code |
| librombios | 🟩 6 of 6 | `src/librombios-release1`: version 3.0.0.87, and its `hooks.s` with the `biostb2` table Release 2 replaced with `__CompatibilityMode` |
| libmml2d, libmltxt, libmml3d, libmutil | 🟨 12 members more than Release 2 differ | Release 1 shipped newer source than it built its libraries from: the line numbers in `assert` calls and the copyright years in the version strings differ |
| libAGL, libsynth | 🟨 10 and 1 members more than Release 2 differ | Release 1 built them separately (libsynth 1.43); not looked into yet |

Release 1's headers come from a Windows installer, with CR LF line ends;
the Linux tools, whose preprocessor can't take a backslash before a CR LF,
are given a copy with LF.

## The May 2001 build, through Space Invaders XL

The game links 139 objects. Rebuilding its libraries the way the May 2001
SDK built them:

```mermaid
pie showData
    title Space Invaders XL's 139 objects
    "Rebuilt from source (libraries)" : 106
    "SDK archives (Release 2, 0.86.2)" : 3
    "Game code, compiled from its C++" : 7
    "Game code, assembled from disassembly" : 17
    "Library code not yet rebuilt" : 6
```

| Where they come from | Objects | Built with |
|---|---:|---|
| Rebuilt, 0.86.2 Linux tools | 82 | 46 of libc, 9 of libgcc, 23 of libm3dl (its assembly), 2 of libmutil, NISE's comm bus handler, `crtend` |
| Rebuilt, May 2001 emulation | 14 | `crt0` (`src/crt-may2001`); libc's `memset`, `bget`, `rand`, `fflush`, `findfp`, `fwalk`, `locale`, `s_isinf`; libgcc's `_eh`, `_udivsi3`, `_adddf3`; librombios' `hooks` and `setvec` |
| Rebuilt, Release 2 Windows tools | 2 | libc's `time` and `makebuf` |
| Rebuilt, the game's own build | 6 | `vidset` (36-byte `VidDisplay`); the C++ runtime's `new`, `opnew`, `opdel`, `opvnew`, `opvdel` with setjmp exceptions |
| Rebuilt, February 2000 Windows tools | 2 | libm3dl's `mbm` and `scrmode` |
| Release 2's archives | 1 | libm3dl's `setup` |
| 0.86.2's archives | 2 | `tinfo`, `tinfo2` |
| The game's C++, February 2000 Windows tools at `-O3` | 7 | `MSMemP`, `MSNPicLs`, `global`, `Lscr`, `Repeat`, `Bit`, `File` (the game repository's `src/cpp`) |
| Still from disassembly | 23 | 17 of the game's own; `vfprintf`, `vfiprintf`, `dtoa`, `mprec`, `exception`, NISElib |

The six library objects left all need the real May 2001 compiler (register
allocation, frame layout, delay slots, C++ destructors), except NISElib,
which waits on its last two functions.

## Variants kept for the May 2001 build

| Path | What differs from Release 2 |
|---|---|
| `src/libc-may2001` | newlib 1.7.0's `memset` |
| `src/libgcc/config-may2001` | setjmp exceptions (no `DWARF2_UNWIND_INFO`) |
| `src/libgcc/asm-may2001` | `dec rc0` packed with `addr #0,rx` |
| `src/libnise-may2001` | NISE 1.54 |
| `src/librombios-may2001` | `hooks.s` and `setvec.c` |
| `src/libmutil-may2001` | `vidset.c` with the 36-byte `VidDisplay` |
| `libs/gcc.toml` `variants.may2001` | `exception.cc` from gcc 2.95.2 |

## What would help most

1. **A copy of an SDK of 2001 before 0.86.2**, especially the May 2001
   build or 0.85: its compiler would finish Space Invaders XL's libraries, and
   probably Iron Soldier 3's.
2. **A later egcs-based `mgcc`** (SDK 0.82 to 0.84): the February 2000
   SDK's compiler builds libm3dl's C and Space Invaders XL's own C++ byte
   for byte (7 of its 22 files so far), so a later build is no longer
   needed for those; it might still show whether Iron Soldier 3 used the
   same one.
3. **The compiler T2K was built with** (every call through a register;
   not the February 2000 compiler, which matches none of T2K),
   which would finish libmltxt's and AGL's copies of it, and `crt0`'s
   patches in C (`c_patches.c`, now assembly).
