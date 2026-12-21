# SDK releases

Every NUON SDK release we know of, oldest first. Four survive as complete
copies: the SDK of **February 2000**, **0.86.2**, **Release 1** and
**Release 2**; the others are known from VM Labs' release notes (which the
surviving SDKs carry in `doc/html`) and from the games built with them.

## Timeline

```mermaid
gantt
    title NUON SDK releases and the games built with them
    dateFormat YYYY-MM-DD
    axisFormat %b %Y
    section Merlin SDK
    Merlin SDK (15 Oct 1998)       :milestone, 1998-10-15, 0d
    Merlin SDK (2 Nov 1998)        :milestone, 1998-11-02, 0d
    section Internal (egcs)
    Feb 2000 (have it)             :active, milestone, 2000-02-18, 0d
    0.82                           :milestone, 2000-10-25, 0d
    0.831                          :milestone, 2000-12-01, 0d
    0.832                          :milestone, 2000-12-14, 0d
    0.84                           :milestone, 2000-12-19, 0d
    section Internal (gcc 2.95)
    0.85 beta                      :milestone, 2001-02-12, 0d
    0.85                           :milestone, 2001-03-12, 0d
    May 2001 build (in games)      :crit, milestone, 2001-05-18, 0d
    0.86.2 (have it)               :active, milestone, 2001-06-14, 0d
    section Public
    Release 1 (have it)            :active, milestone, 2001-10-29, 0d
    Release 2 (have it)            :active, milestone, 2001-12-19, 0d
```

0.80 and 0.86 aren't on the chart, for want of dates, nor the community's
2023 repackaging.

## At a glance

| Release | Date | Kind | Copy | Compiler | llama | Highlights |
|---|---|---|---|---|---|---|
| Merlin SDK | 15 Oct 1998, 2 Nov 1998 | internal | — | ? | 2.03 | `libbios`; audio in `libmaud1`/`libmaud2`; first MGL |
| **February 2000** | 18 Feb 2000 | internal | **yes** | egcs 1.1.1 `mgcc` (`cc1` of 9 Feb 2000) | 2.51 | ROM BIOS on MPE 3 (`-mrom`, `-mpe3`); configurable stack address; NISE 0.95; Tcl/Tk 8.1 included |
| 0.80 | before 0.82 | internal | — | ? | ? | mentioned only as having the old BIOS for old-style joysticks |
| 0.82 | 25 Oct 2000 | internal | notes | egcs `mgcc` | 2.59 | Impulse libraries; major mGL upgrade; debug stub and mload 4.9.0 |
| 0.831 | 1 Dec 2000 | internal | notes | egcs `mgcc` | ? | BIOS libraries stop corrupting `r15`; 2k 2-way data cache; mml2d 2.21 |
| 0.832 | 14 Dec 2000 | internal | notes | egcs `mgcc` | 2.6.4 | debug stub 4.9.3 required |
| 0.84 | 19 Dec 2000 | internal | notes | egcs `mgcc` | 2.6.8 | NISE 1.51; `crt0` patches the nuon57 audio streaming bug; m3dl 3.05 |
| 0.85 beta | 12 Feb 2001 | internal | notes | **gcc 2.95.2** | 2.74 | first gcc-based `mgcc`; `collect2`; linker 2.9.10; `libbios` and `libg2c` removed |
| 0.85 | 12 Mar 2001 | internal | notes | gcc 2.95.2 | ? | NISE 1.52; BIOS 1.03.16.00; `crt0` gets CVS tags |
| May 2001 build | May 2001 | ? | inside games | gcc 2.95.2 (inferred) | ? | `crtcore` 1.24, `c_patches` 1.12.2.5, NISE 1.54; see [Games](Games) |
| 0.86 | Mar to Jun 2001 | internal | — | **gcc 2.95.3** | ? | named in 0.86.2's notes as the release that moved to MGCC 2.95.3 |
| **0.86.2** | 14 Jun 2001 | internal ("developer SDK") | **yes** | gcc 2.95.3 (`cc1` of 28 and 29 Mar 2001) | 2.80 | `VidDisplay` grows to 40 bytes; Puffin 5 beta; Linux and Windows hosts |
| **Release 1** | 29 Oct 2001 | public | **yes** | gcc 2.95.3 (`cc1` of 13 Aug 2001) | 2.83 | the first public SDK; Windows; CreateNuonCD 1.06; librombios 3.0.0.87, mml2d 2.27 |
| **Release 2** | 19 Dec 2001 | public | **yes** | gcc 2.95.3 (`cc1` of 13 Aug 2001) | 2.84 | Windows 2000 only; Samsung DVD-N501 firmware 51+; `libsprite`; AGL replaces Impulse |

The compiler column for 0.82 to 0.84 is inferred (the February 2000 SDK's
is read from its `cc1`): 0.85 beta's notes
introduce gcc 2.95.2, and Release 2's `compiler.html` says the compiler
"is now based on gcc 2.95.3 rather than on egcs". These are all versions
of one `mgcc`, VM Labs' port of GCC, which followed egcs until egcs became
mainline GCC with 2.95 (see [Toolchains](Toolchains#compiler-lineage)).

"Internal" releases went to VM Labs' licensed developers under NDA; the
pages say "For VM Labs internal use only". The public releases were for
anyone with a Samsung DVD-N501, and every program they build shows a
warning screen unless VM Labs authenticated it.

## The releases in more detail

### Merlin SDK (1998 to 1999)

"Merlin" was VM Labs' name for the technology until the NUON name was
announced in October 1998. `doc/html/sdk_history.html` (not maintained
after early 1999) lists releases of 15 October and 2 November 1998:

- `libbios.a` appears, to be linked into every program.
- Audio moves into `libmaud1.a` (with the synth, on its own MPE) and
  `libmaud2.a` (PCM only, on MPE 0).
- llama 2.03, a preliminary MGL (OpenGL-style 3D), the PuffinTK debugger.

Every readme from then on is headed "Readme Page for VM Labs SDK (May 10,
1999)", including Release 2's (`doc/html/sdk_news.html`), so the heading
was kept from a release of May 1999 we know nothing else about. What the
readmes once credited to that date (a ROM-based BIOS on MPE 3, a stack
address of your own) is new in the February 2000 release below.

### February 2000

The oldest SDK we have, and the only one from the egcs years. It turned
up in December 2026 as archive.org's
[vmlabsNuonSDK_2000.02.11](https://archive.org/details/vmlabsNuonSDK_2000.02.11):
`vmlabs.ZIP` (29 MB, sha256 `0fc8e959…`), a `vmlabs` folder zipped on
18 October 2000. Its readme is dated 18 February 2000, its newest files
25 February 2000.

What its readme calls new:

- programs for a **ROM-based BIOS on MPE 3** (`mgcc -mrom -mpe3`), with a
  flash update for the development system and a new debug stub;
- a stack at an address of your own (`__stack_top`);
- C and C++ headers "significantly revised";
- the media access functions, "not 100% reliable" over Ethernet;
- Tcl/Tk 8.1, which Puffin needs, included.

It also admits that the release "was pushed out the door very, very
quickly", that the caches are set up as 3K instruction and 3K data, and
that some samples still assume the old setup.

Its tools:

- **Windows:** `mgcc` and `cc1`/`cc1plus` built from **egcs-2.91.60**
  (egcs 1.1.1) on 9 February 2000, llama **2.51** (18 February 2000),
  vmld **2.8.1**, Puffin and PuffinTK, XLISP.
- **Linux:** llama, vmld, vmdump, vmstrip, coffdump, h2i and zcoff, but
  no compiler (its makefiles name a `merlin-local-gcc` 2.8.0).

Its libraries and their versions are on
[Library versions](Library-Versions). The C runtime is newlib "nuon
version 6". There are four builds of `libbios`:
- 0.62 for MPE 0;
- 0.62 for MPE 3 (`libbios3.a`);
- 0.60 "reference" and "samsung" builds.

There's also `librombios` 0.62 for the ROM BIOS. The audio libraries are
the old `libmaud1` 1.04 and `libmaud2` 1.25, `libsynth` 1.2, and NISE
0.95; there's also `libmpeg` and `libg2c`.

`lib/src` has the source of:
- the start-up code (`crtcore.s`);
- libjpeg (IJG's `JPEG-6A.ZIP`);
- libm3dl from August 1999, with its inner-loop programs;
- libmgl, libmml2d (with libmltxt and the MRP library), libmml3d and
  libmutil.

Elsewhere in the folder:
- `ROM Images` holds the flash images of the time: `aries-dvd.bin`,
  `aries-fract.bin`, `boot8M.bin` and `gmidiRev1-4.sbi`, the General MIDI
  wavetable;
- `VTool` holds the synth's General MIDI instruments;
- there are 3D Studio MAX plug-ins for M3DL and mGL, and the samples and
  tutorials of the time.

nuon-sdk-decomp uses it (`make ref FEB2000_ZIP=vmlabs.ZIP`):
- for the game scan;
- as the `feb2000` toolchain, whose compiler builds libm3dl 3.05's C byte
  for byte. The same compiler, or one close to it, built Space Invaders
  XL's own code: see
  [Toolchains](Toolchains#the-game-developers-compiler).

### 0.82 to 0.84 (October to December 2000)

The last releases with the egcs-based `mgcc`. They are well documented in
`LibraryUpdates*.html` and `ReleaseChanges*.html`; see
[Library versions](Library-Versions) for what changed in each library. The
assembler moved quickly: llama 2.59 (0.82), 2.6.4 (0.832), 2.6.8 (0.84).
llama 2.6.8 was the first to shrink `#nnnn,rk` operands of logical
instructions to the `#n,<>#m,rk` form, which is how we know libm3dl 3.05
was assembled before 0.84.

### 0.85 beta and 0.85 (February and March 2001)

**0.85 beta** moved `mgcc` up to gcc 2.95.2 (adding `collect2` as the
linker driver), with llama 2.74 and linker 2.9.10. newlib became "nuon
version 10": rebuilt with gcc 2.95.2, faster `memcpy`/`memmove`/`bcopy`,
and the `_VidNotchFilter` call. `libbios.a` (replaced by `librombios.a`)
and `libg2c.a` (Fortran) were removed.

**0.85** brought newlib "nuon version 11" (a `memmove` fix), NISE 1.52
(`AUDIOScale`), BIOS 1.03.16.00, and CVS tags in `crt0.o`, which is why
games built from then on name the `crt0` sources they contain.

### The May 2001 build

Space Invaders XL and Iron Soldier 3 contain an SDK we have no copy of.
Their `crt0` names its sources:

| File | Space Invaders XL | Iron Soldier 3 | 0.86.2 |
|---|---|---|---|
| `crtcore.s` | 1.24, 3 May 2001 | 1.24, 3 May 2001 | 1.24 |
| `c_patches.c` | 1.12.2.5, 5 May 2001 | 1.12.2.5, 5 May 2001 | 1.14 |
| `patch.s` | 1.24.2.6, 5 May 2001 | 1.27, 18 May 2001 | 1.31 |

Revision numbers like `1.12.2.5` are on a CVS branch, so this was probably
a maintenance build off the 0.85 line rather than a 0.86 pre-release. Its
libraries agree: NISE 1.54, the 36-byte `VidDisplay` that 0.86.2 corrected
to 40 bytes, gcc 2.95.2's C++ exception code, and a compiler that is not
0.86.2's (see [Toolchains](Toolchains#the-may-2001-compiler)).

### 0.86 and 0.86.2 (June 2001): the developer SDK

0.86.2's notes say 0.86 moved the compiler to "MGCC 2.95.3", with fixes
for short values and for volatile sub-word writes, and renamed `cpp` to
`vmcpp`. 0.86.2 itself (14 June 2001) brought llama 2.80, Puffin 5.0.02
beta, debug stub 4.9.5, mload 4.9.6, and `video.h`'s missing `fps` field.

This is the SDK in the "Offical SDK" folder of `NUON_Tech_Data.zip`
(`releaseNumber.txt` says `0.86.2`). It has:

- `bin/linux` and `bin/windows`: the same compiler built for both hosts
  (`cc1` of 28 March 2001 for Linux, 29 March for Windows), llama 2.80 of
  5 June 2001, vmld 2.9.14.
- `lib`: every library, also in `install/sdk-linux.tgz` and
  `install/sdk-win.zip` (identical files). Its C library was built with
  the Linux tools: `vfprintf` and `vfiprintf` rebuild byte for byte with
  them from newlib 1.7.0.
- `lib/src`: source for libjpeg, libm3dl (only 3.02, though the library is
  3.05), libmgl, libmml2d (with libmltxt and the MRP library), libmml3d
  and libmutil.

Note that the `lib` folder's `libio.a` and `libiostream.a` were damaged by
a line-ending conversion, in the installers too.

### Release 1 (29 October 2001)

The first public SDK: "This is the first public release of the NUON SDK.
We wanted to release it as quickly as possible." Like Release 2 it is for
Windows and the Samsung DVD-N501. It turned up as `NUON_SDK.exe`, an
InstallShield 6 installer built on 29 October 2001 (sha256 `af4a7a69…`);
nuon-sdk-decomp's `tools/nuon-isx.py` unpacks it without running it.

Release 2 changed less than its readme suggests:

- **The same compilers:** `cc1.exe` and `cc1plus.exe` are the 13 August
  2001 build, byte for byte, and `vmld` is the same 2.9.15.
- **The same runtime:** `libc`, `libm`, `libgcc`, `libio`, `libiostream`,
  `libstdc++`, `libm3dl` and all five start-up objects are the same files
  in both.
- **llama 2.83** (31 August 2001) instead of 2.84, and CreateNuonCD 1.06
  instead of 1.08.
- **Fifteen libraries** that Release 2 reassembled with llama 2.84; four
  also changed version: librombios and libpe (3.0.0.87, then 3.0.0.88),
  libmml2d (2.27, still with lines and ovals, then 2.28), and libsynth
  (1.43 built on 15 October, then rebuilt on 10 December).
- **Six headers** (`bios.h`, `mediaio.h`, `mml2d.h`, `mpe.h`,
  `sysinfo.h`, `sys/ioctl.h`), with Release 2 adding the low-level file
  calls and TV output types.
- No `libsprite`, no `experimental` UI framework; the `Video/safearea`
  sample that Release 2 removed is still there.

### Release 2 (19 December 2001)

The second public SDK: Windows 2000 only, for the Samsung DVD-N501 with
firmware 51 or later. Compared with Release 1 (above) it added the `experimental`
UI framework, `libsprite.a` (with the Chomp and VMBalls4 samples),
16/8/4-bit `libterm.a`, CreateNuonCD 1.08, and llama 2.84, with every
library reassembled by it. librombios and libpe went to 3.0.0.88 and
libmml2d to 2.28.

Its tools are Windows-only: `cc1` of 13 August 2001, llama 2.84 of
20 September 2001, vmld 2.9.15. Its libraries were built with them (we
rebuild them under Wine), with the C++ runtime switched to DWARF 2
unwinding.

It survives as `sdk2.zip` on archive.org (an InstallShield package dated
21 December 2001) and installed in
[cubanismo/nuon-sdk](https://github.com/cubanismo/nuon-sdk).

### cubanismo/nuon-sdk (2023 to 2024)

A community repackaging that runs on current Linux and Windows. It starts
from a fresh Release 2 install (`2170aa4`), then adds:

- Linux tools, headers, libraries and library source from 0.86.2's
  `sdk-linux.tgz` (`213e4e9`), with 0.86.2's `libjpeg.a` and `libmgl.a`
  replacing Release 2's (`9d8efde`), because they work with both
  compilers.
- `libsynth2` and the `sprite2` library from DragonShadow Industries, and
  the N50x CD reading library.
- Wine wrappers, path fixes, a floating-point multiply fix, and tools for
  making `NUON.CD` and blessing discs.

nuon-sdk-decomp uses it for the SDK tools (both builds), and keeps
reference trees of Release 2, Release 1 and 0.86.2 to compare against.

## Where the copies come from

| Copy | Contents | Where |
|---|---|---|
| `NUON_Tech_Data.zip` | 0.86.2 SDK, installers, docs, Composer Kit, hardware docs | [thehelper.net forum thread](https://www.thehelper.net/threads/you-want-this-nuon-official-sdk-nuon-schematics-nuon-manuals-and-more.24167/) (Google Drive link) |
| `NUON_SDK.exe` | Release 1 InstallShield package (sha256 `af4a7a69b751a112…`) | a copy of the original installer |
| `sdk2.zip` | Release 2 InstallShield package (`NUON_SDK2.exe`) | archive.org |
| cubanismo/nuon-sdk | Release 2 + 0.86.2 Linux tools + community additions | [GitHub](https://github.com/cubanismo/nuon-sdk) |

**Wanted:** any copy of an SDK before 0.86.2, or of the May 2001 build.
Even just a `bin` folder would tell us which compiler built the early
games.
