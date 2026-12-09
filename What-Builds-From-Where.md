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

"Members" are the objects in the archive. **match**: identical; **pad**:
identical but for junk the VM Labs tools left in alignment padding;
**flag**: identical but for one section flag, from instructions our llama
encodes differently and the source writes as raw words.

| Library | Members | Exact (match + pad + flag) | Source | Not yet |
|---|---:|---|---|---|
| libm, libm_p | 162 | 🟩 162 | newlib 1.7.0 | — |
| libgcc | 77 | 🟩 77 | gcc 2.95.3, VM Labs' assembly (`src/libgcc/asm`), target headers (`src/libgcc/config`) | — |
| libio | 49 | 🟩 49 | gcc 2.95.3 | — |
| libmgl | 23 | 🟩 23 | VM Labs' source | — |
| libjpeg | 47 | 🟩 47 | VM Labs' source | — |
| libmml2d | 62 | 🟩 62 | VM Labs' source | — |
| libmml3d | 11 | 🟩 11 | VM Labs' source | — |
| libmutil | 15 | 🟩 15 | VM Labs' source | — |
| librombios | 6 | 🟩 6 | `src/librombios` | — |
| crtend.o | 1 | 🟩 1 | `src/crt` | — |
| libiostream | 57 | 🟩 56 | gcc 2.95.3 | `builtinbuf`: code identical, one symbol name ¹ |
| libstdc++ | 74 | 🟩 71 | gcc 2.95.3 | `cstringi`, `builtinbuf`: one symbol name ¹; `strerror`: a longer message table |
| libc, libc_p | 244 | 🟨 240 | newlib 1.7.0, VM Labs' C and assembly in `src/libc` (with the file, socket and network calls) | `vfprintf`, `vfiprintf`, `gmon`, `profil2` |
| libm3dl | 42 | 🟨 34 | `src/libm3dl` (assembly from disassembly), version | 5 C members (compiler from 2000), 3 without source |
| libnise | 4 | 🟨 1 | `src/libnise` (decompiled) | NISElib: 46 of 47 functions, 2 without source |
| libmltxt | 19 | 🟨 4 | VM Labs' source; T2K's `tsimem.c` started | the T2K font engine (14 members), built by a compiler we don't have (every call through a register) |
| crt0, gcrt0, crt0p, gcrt0p | 4 | 🟩 4 | `src/crt/crt0.s`: assembly from the objects, one source for all four | `c_patches.c` is there as its compiled code, not yet C |
| libpe | 17 | 🟨 4 | `src/libpe`: its assembly, `DVDEntity.cpp` (`-Os -fno-exceptions`), most of `ozBitStream.cpp` | 11 C++ members (no header: `dvd.h` reconstructs the classes); `TM` and the stream printers call through registers |
| libsynth | 6 | 🟩 4 | `src/libsynth`: its assembly, `synthapi.c` and `audioapi1.c` (`-O`) | the synth's MPE program, and the object with the wavetable |
| libsprite | 5 | 🟨 1 | `src/libsprite`: comm handler; `queue.c`; `tga2.c` 3 of 4 functions (`-Os`, a compiler with 32-bit alignment) | the sprite C and its MPE code |
| libmovie, libterm | 3 | ⬜ 0 | first versions of `playClip.c`, `termemu.c` | register allocation still differs (libterm's font is a bitmap) |
| libAGL, libAGLEffects, libNuonAGL | 128 | ⬜ 0 | `hsRefCnt.cpp` started (AlphaMask's AGL, C++, `-O2` with exceptions; headers in `include/impulse`) | about 2,400 functions |

¹ gcc names the frame-information symbol of these files after the time
and process ID of the build, which can't be reproduced.

The current numbers are always in
[`docs/status.md`](https://github.com/jim-edwards/nuon-sdk-decomp/blob/main/docs/status.md)
(`make status`).

## Release 1, library by library

Release 1 shares Release 2's compilers and much of its library code, so
the same sources rebuild it, with its own llama 2.83 in place of 2.84
(`make status-release1`, written to
[`docs/status-release1.md`](https://github.com/jim-edwards/nuon-sdk-decomp/blob/main/docs/status-release1.md)):

| Libraries | Against Release 1 | Why |
|---|---|---|
| libc, libm, libgcc, libio, libiostream, libstdc++, libm3dl, start-up objects | same as Release 2 | the same files |
| libjpeg, libmgl, libpe's and libsynth's assembly | 🟩 every member with source | reassembled with llama 2.83, which the sources reproduce |
| librombios | 🟩 6 of 6 | `src/librombios-release1`: version 3.0.0.87, and its `hooks.s` with the `biostb2` table Release 2 replaced with `__CompatibilityMode` |
| libmml2d, libmltxt, libmml3d, libmutil | 🟨 all but 11 members | Release 1 shipped newer source than it built its libraries from: the line numbers in `assert` calls and the copyright years in the version strings differ |

## The May 2001 build, through Space Invaders XL

The game links 139 objects. Rebuilding its libraries the way the May 2001
SDK built them:

```mermaid
pie showData
    title Space Invaders XL's 139 objects
    "Rebuilt from source (libraries)" : 104
    "SDK archives (Release 2, 0.86.2)" : 5
    "Game code, assembled from disassembly" : 24
    "Library code not yet rebuilt" : 6
```

| Where they come from | Objects | Built with |
|---|---:|---|
| Rebuilt, 0.86.2 Linux tools | 82 | 46 of libc, 9 of libgcc, 23 of libm3dl (its assembly), 2 of libmutil, NISE's comm bus handler, `crtend` |
| Rebuilt, May 2001 emulation | 14 | `crt0` (`src/crt-may2001`); libc's `memset`, `bget`, `rand`, `fflush`, `findfp`, `fwalk`, `locale`, `s_isinf`; libgcc's `_eh`, `_udivsi3`, `_adddf3`; librombios' `hooks` and `setvec` |
| Rebuilt, Release 2 Windows tools | 2 | libc's `time` and `makebuf` |
| Rebuilt, the game's own build | 6 | `vidset` (36-byte `VidDisplay`); the C++ runtime's `new`, `opnew`, `opdel`, `opvnew`, `opvdel` with setjmp exceptions |
| Release 2's archives | 3 | libm3dl's C members |
| 0.86.2's archives | 2 | `tinfo`, `tinfo2` |
| Still from disassembly | 30 | 24 of the game's own; `vfprintf`, `vfiprintf`, `dtoa`, `mprec`, `exception`, NISElib |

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

1. **A copy of any SDK before 0.86.2**, especially the May 2001 build or
   0.85: its compiler would finish Space Invaders XL's libraries, and
   probably Iron Soldier 3's.
2. **The egcs-based compiler** (SDK 0.84 or earlier): libm3dl's C, and
   perhaps the games' own code.
3. **Source or decompilation** of the rest of libpe, AGL and T2K, which no
   SDK shipped, and `crt0`'s patches in C (`c_patches.c`, now assembly).
