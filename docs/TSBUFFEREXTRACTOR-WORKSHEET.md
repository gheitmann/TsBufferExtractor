# TsBufferExtractor 0.6.2.0 — Port-Worksheet (MediaPortal 1.39 TV Server)

## Quelle

| | |
|---|---|
| Repo | `github.com/regeszter/TsBufferExtractor`, HEAD `12ddbe4` "fix" (2017-05-27) |
| Projekte | `TsBufferExtractor.csproj` (TV-Server-Plugin, `ITvServerPlugin`, `SetupTv.SectionSettings`), `TsBufferExtractor.Interface/TsBufferExtractor.Interface.csproj` |
| Installer | keiner im Repo (auch keine GitHub-Releases) |

## Buildhuerden und Fixes

1. HintPaths zeigten auf `..\..\..\..\..\..\..\Program Files\Team MediaPortal\MediaPortal TV Server\...` (nicht existent) -> Normalisierer `mp-tools/tsbuffer_paths.py` (11 + 1 Ersetzungen, 0 nicht gefunden) auf `C:\Program Files\Team MediaPortal\MediaPortal TV Server` inkl. `TvService.exe`, `TvBusinessLayer`, `TvControl`, `TVDatabase`, `TvLibrary.Interfaces`, `PluginBase`, `SetupControls`, `Gentle.*`, `Common.Utils`.
2. Interface-Projekt zuerst gebaut (0 Fehler), DLL nach `TsBufferExtractor.Interface\bin\Release\` gelegt; Hauptprojekt referenziert sie dann absolut.
3. Ziel-Framework v4.0 -> v4.7.2, `GenerateSerializationAssemblies=Off`; `CompatibleVersion("1.15.100.0")` -> `("1.39.0.0", "1.15.100.0")` in beiden AssemblyInfo.cs.
4. Build: Interface 0 Fehler/0 Warnungen (4.608 B), Plugin 0 Fehler/6 Warnungen (26.624 B), beide AnyCPU.
5. Laufzeit-Ersatz: `mp-tools/tvserver_probe.exe` (C#-Probe, laedt Plugin-DLL per `Assembly.LoadFrom`, AssemblyResolve auf TV-Server-Ordner, sucht `ITvServerPlugin`-Typen, erzeugt Instanz, liest Eigenschaften) -> `TsBufferExtractor, Version=0.6.2.0`, `SetupTv.Sections.TsBufferExtractorSetup`, `TsBufferExtractor.TsBufferExtractor`, `Name=TsBufferExtractor`, `Version=0.6.2.0`, `Author=regeszter`. `Start()` bewusst nicht aufgerufen (braucht laufenden TV Server + Port 9998).
6. Eigenes Paket: `tools/build_template.py`, MpeIndex `installable=2`, `tools/package.py`: `%TvServerPlugins%\TsBufferExtractor.dll` + `TsBufferExtractor.Interface.dll`, Version 0.6.2.999, MP-Dependency 1.4.0.0-1.999 WarnOnly.

## Tests

| Lauf | Ergebnis |
|---|---|
| Build | 0 Fehler, 6 Warnungen |
| Probe gegen 1.39 TV Server Libraries | Plugin instanziiert, Metadaten gelesen (s. o.) |
| TV Server Service | nicht getestet (kein portabler TV-Server-Testclient) |

## Paket

2 Dateien, 15.400 B, SHA-256 `557add51aa04e481c11a657b4a83877ab1da8f4c6b2dea5e23f8832c40a328df`.
