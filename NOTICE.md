# NOTICE

TsBufferExtractor for MediaPortal 1.39 is an unofficial community port of
TsBufferExtractor 0.6.2.0 by regeszter.

## Original project

- Name: TsBufferExtractor (TV Server plugin + TsBufferExtractor.Interface)
- Source: https://github.com/regeszter/TsBufferExtractor (HEAD 12ddbe4 "fix",
  2017-05-27)
- Author: regeszter
- Forum: https://forum.team-mediaportal.com/threads/tsbufferextractor-plugin-for-tvserver.125776/
- Licence: no licence file in the repository; all rights remain with the author.

## Changes made for this port

1. `TsBufferExtractor.csproj` and `TsBufferExtractor.Interface\TsBufferExtractor.Interface.csproj`:
   HintPaths pointed to a non-existent relative `..\..\..\..\..\..\..\Program Files\Team MediaPortal\...`
   tree. Re-pointed to the MediaPortal 1.39 TV Server folder
   (`C:\Program Files\Team MediaPortal\MediaPortal TV Server\*.dll`, incl. `TvService.exe`,
   `TvBusinessLayer`, `TvControl`, `TVDatabase`, `TvLibrary.Interfaces`, `PluginBase`,
   `SetupControls`, `Gentle.*`, `Common.Utils`); the Interface project reference points to the
   built `TsBufferExtractor.Interface.dll`.
2. Target framework raised from .NET 4.0 to .NET 4.7.2,
   `GenerateSerializationAssemblies=Off`.
3. `Properties\AssemblyInfo.cs` (both projects): `CompatibleVersion("1.15.100.0")` ->
   `CompatibleVersion("1.39.0.0", "1.15.100.0")`.
4. New installer package (upstream has no xmp2): `tools/build_template.py`, `MpeIndex`,
   `tools/package.py` - version 0.6.2.999, destination `%TvServerPlugins%`.

MediaPortal is a trademark of its respective owners. This port is not affiliated
with or endorsed by the MediaPortal team.
