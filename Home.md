# NUON SDK history and recovery

This wiki records what is known about every NUON SDK VM Labs released:
when each came out, which compiler and assembler it shipped with, which
version of each library it contained, which SDK each commercial game was
built with, and which of those libraries
[nuon-sdk-decomp](https://github.com/jim-edwards/nuon-sdk-decomp) can now
rebuild from source.

It is a working record. Where something is inferred rather than read from a
file, the page says so and gives the evidence.

## The short version

- VM Labs released SDKs internally from 1998 (still under the name
  "Merlin") through **0.86.2 in June 2001**, then two public releases for
  homebrew developers: **Release 1 (29 October 2001)** and **Release 2
  (19 December 2001)**.
- Four complete SDKs survive that we know of:
  - the SDK of **February 2000** (on archive.org since December 2026),
    the only one with the egcs-based compiler, which built the games'
    own code or was close to the one that did;
  - **0.86.2**, the developer SDK in `NUON_Tech_Data.zip`;
  - **Release 1** and **Release 2**, which share their compilers and C
    runtime.

  Everything else is known from the release notes they carry, and from
  the games.
- `mgcc` was always VM Labs' port of GCC, moved up through GCC's
  versions: from 2.6.3 or 2.7, along the **egcs** line until SDK 0.84
  (December 2000), then **gcc 2.95.2** from 0.85 beta (February 2001) and
  **gcc 2.95.3** from 0.86. Each version generates recognisably different
  code, which is how we tell which SDK built a game.
- Space Invaders XL and Iron Soldier 3 were built with an SDK from
  **May 2001** that we don't have: between 0.85 and 0.86.2.

![Library versions in each SDK release](https://raw.githubusercontent.com/wiki/jim-edwards/nuon-sdk-decomp/images/library-versions.svg)

## How the pieces fit

```mermaid
flowchart LR
    feb["February 2000<br/><b>have it</b>"]
    old["0.82 to 0.85<br/>Oct 2000 to Mar 2001<br/><i>notes only</i>"]
    may["May 2001 build<br/><i>only inside games</i>"]
    dev["0.86.2<br/>14 Jun 2001<br/><b>have it</b>"]
    r1["Release 1<br/>29 Oct 2001<br/><b>have it</b>"]
    r2["Release 2<br/>19 Dec 2001<br/><b>have it</b>"]
    early(["Tempest 3000, Freefall 3050,<br/>Next Tetris, Merlin Racing,<br/>Ballistic, Crayon Shin-chan 3"])
    sixl(["Space Invaders XL,<br/>Iron Soldier 3"])
    feb --> old --> may --> dev --> r1 --> r2
    feb -. "C runtime" .-> early
    old -. built .-> early
    may -. built .-> sixl

    classDef have fill:#dafbe1,stroke:#1a7f37,color:#1f2328
    classDef missing fill:#fff8c5,stroke:#bf8700,color:#1f2328
    classDef game fill:#ddf4ff,stroke:#0969da,color:#1f2328
    class feb,dev,r1,r2 have
    class old,may missing
    class early,sixl game
```

Green: we have a copy. Yellow: known only from documents or games. Blue:
games.
nuon-sdk-decomp rebuilds libraries against Release 2 and against the two
May 2001 games; see [What builds from where](What-Builds-From-Where).

## Pages

| Page | What it covers |
|---|---|
| [SDK releases](SDK-Releases) | Every known release, with dates, what changed, and where copies come from |
| [Toolchains](Toolchains) | The compilers, assemblers and linkers, and how to recognise each from its code |
| [Library versions](Library-Versions) | Each library's version history across the releases |
| [Games](Games) | Which SDK each commercial game was built with, and the evidence |
| [What builds from where](What-Builds-From-Where) | For each library, the source it rebuilds from, the tools, and how much matches |
| [Signing keys](Signing-Keys) | The three SDK OpenPGP keys, their public keys and checksums, what each signs, and the state of recovering the locked ones |

## Sources

Everything here comes from files anyone can check:

- **`NUON_Tech_Data.zip`** (the "Offical SDK" folder): SDK internal release
  0.86.2, with its Linux and Windows installers and VM Labs' release notes
  for 0.82 to 0.86.2.
- **The SDK of February 2000**: `vmlabs.ZIP` of archive.org's
  [vmlabsNuonSDK_2000.02.11](https://archive.org/details/vmlabsNuonSDK_2000.02.11),
  an internal release with its libraries, library sources and Windows
  tools.
- **SDK Release 1**: its installer, `NUON_SDK.exe` (29 October 2001),
  unpacked with nuon-sdk-decomp's `tools/nuon-isx.py`.
- **SDK Release 2** as installed in
  [cubanismo/nuon-sdk](https://github.com/cubanismo/nuon-sdk) (commit
  `2170aa4`), whose `vmlabs/readme.html` describes the changes since
  Release 1, and whose `doc/html` keeps the older release notes.
- **The games' own programs**, which carry version strings and code from
  the SDK they were built with.
- **Rebuilding the libraries**: when a library rebuilds byte for byte with
  a given compiler and source, that pins down what VM Labs used.
