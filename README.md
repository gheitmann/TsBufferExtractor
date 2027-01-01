# TsBufferExtractor for MediaPortal 1.39 (TV Server)

## Original project

- Original repository: https://github.com/regeszter/TsBufferExtractor
- Original author(s): regeszter
- Licence: No licence file in the repository; all rights remain with the author.
- This repository is an unofficial MediaPortal 1.39 port maintained by the
  Mediaportal-Plugin-Team. All credit for the original work remains with its authors.

TsBufferExtractor is a **TV Server plugin**. It listens to the TV Server events
and copies the timeshift `.ts` file when a recording/schedule event fires
(`CopyTimeShiftFile`), merges the resulting chunks, and it registers a remoting
server (`HttpChannel`, port 9998, `TsBufferExtractorServer`) with the
`TsBufferExtractor.Interface` interface so external tools can extract the
current timeshift buffer. It has a configuration section in TV Server
Configuration (*TsBufferExtractor*).

This repository is an **unofficial MediaPortal 1.39 port** of TsBufferExtractor
0.6.2.0 (author regeszter, `github.com/regeszter/TsBufferExtractor`,
HEAD `12ddbe4`).

## Version and package

| Item | Value |
|---|---|
| Version | **0.6.2.999** (upstream assembly 0.6.2.0) |
| Package | `dist/TsBufferExtractor-0.6.2.999-MP139.mpe1` - 2 payload files, 15.400 B |
| Files | `%TvServerPlugins%\TsBufferExtractor.dll` (AnyCPU, 26.624 B), `TsBufferExtractor.Interface.dll` (AnyCPU, 4.608 B) |

## Port changes

- HintPaths pointed at a non-existent `..\..\..\..\..\..\..\Program Files\Team MediaPortal\...`
  tree -> re-pointed to the 1.39 TV Server folder (incl. `TvService.exe`,
  `TvBusinessLayer`, `TvControl`, `TVDatabase`, `TvLibrary.Interfaces`,
  `PluginBase`, `SetupControls`, `Gentle.*`, `Common.Utils`); .NET 4.0 -> 4.7.2;
  `GenerateSerializationAssemblies=Off`; `CompatibleVersion("1.39.0.0", "1.15.100.0")`
  in both projects.
- New installer (upstream has none): 2 files to `%TvServerPlugins%`, version
  0.6.2.999, MediaPortal dependency 1.4.0.0 - 1.999 (warning only).

## Verification

| Check | Result |
|---|---|
| Build (MSBuild, Build Tools 18) | `TsBufferExtractor.Interface.dll` 0 errors, `TsBufferExtractor.dll` 0 errors / 6 warnings, both AnyCPU |
| Instantiation against 1.39 TV Server libraries (`mp-tools/tvserver_probe.exe`) | `loaded: TsBufferExtractor, Version=0.6.2.0`; types `SetupTv.Sections.TsBufferExtractorSetup` (SetupTv section) and `TsBufferExtractor.TsBufferExtractor` (`ITvServerPlugin`) found; instance created: `Name = TsBufferExtractor`, `Version = 0.6.2.0`, `Author = regeszter` |

Not verified: a run inside the TV Server service (no portable TV Server test
setup) - the actual buffer-copy/remoting behaviour on port 9998 was not exercised.

Origin and licence: see `NOTICE.md`.
