# -*- coding: utf-8 -*-
"""TsBufferExtractor 0.6.2.999: MpeIndex-Template (TV-Server-Plugin + Interface-DLL)."""
from __future__ import annotations

import copy
import os
import uuid
import xml.etree.ElementTree as ET

ROOT = r"C:\OpenCode\TsBufferExtractor"
SECTIONS = r"C:\OpenCode\MPCleaner\packaging\sections.xml"
OUT = os.path.join(ROOT, "packaging", "template.xml")
NS = uuid.UUID("8a4c1c2e-6d1b-4a7e-b93f-0e5c9a1d2b77")
VERSION = (0, 6, 2, 999)

FILES = [
    (r"build\x64\TsBufferExtractor.dll", "%TvServerPlugins%\\TsBufferExtractor.dll", "TV Server plugin"),
    (r"build\x64\TsBufferExtractor.Interface.dll", "%TvServerPlugins%\\TsBufferExtractor.Interface.dll", "shared interface for the remoting server"),
]


def version(parent, major, minor, build, revision):
    for tag, value in (("Major", major), ("Minor", minor), ("Build", build), ("Revision", revision)):
        ET.SubElement(parent, tag).text = str(value)
    return parent


root = ET.Element("PackageClass")
ET.SubElement(root, "Version").text = "2.0"
deps = ET.SubElement(ET.SubElement(root, "Dependencies"), "Items")
dep = ET.SubElement(deps, "DependencyItem")
ET.SubElement(dep, "Type").text = "MediaPortal"
ET.SubElement(dep, "Id")
version(ET.SubElement(dep, "MinVersion"), 1, 4, 0, 0)
version(ET.SubElement(dep, "MaxVersion"), 1, 999, 999, 999)
ET.SubElement(dep, "WarnOnly").text = "true"
ET.SubElement(dep, "Message").text = "TsBufferExtractor 0.6.2.999 targets MediaPortal 1.39 TV Server. Other releases are unverified."
ET.SubElement(dep, "Name").text = "MediaPortal"
ET.SubElement(dep, "Condition").text = "None"

sections = copy.deepcopy(ET.parse(SECTIONS).getroot())
for el in sections.iter("Value"):
    if el.text:
        el.text = el.text.replace("MPCleaner", "TsBufferExtractor")
root.append(sections)

general = ET.SubElement(root, "GeneralInfo")
ET.SubElement(general, "Name").text = "TsBufferExtractor 0.6.2 (MP 1.39 TV Server)"
ET.SubElement(general, "Id").text = str(NS)
ET.SubElement(general, "Author").text = "regeszter; 1.39 port by gheitmann"
ET.SubElement(general, "HomePage").text = "https://github.com/gheitmann/TsBufferExtractor"
ET.SubElement(general, "ForumPage").text = "https://forum.team-mediaportal.com/threads/tsbufferextractor-plugin-for-tvserver.125776/"
ET.SubElement(general, "UpdateUrl")
version(ET.SubElement(general, "Version"), *VERSION)
ET.SubElement(general, "ExtensionDescription").text = (
    "TsBufferExtractor is a TV Server plugin: it copies the timeshift .ts file when a recording "
    "starts (schedule/recording events), merges the copied chunks and exposes a remoting server "
    "(HTTP channel, port 9998) with an interface for external tools. Configuration section in TV Server "
    "Configuration. Unofficial MediaPortal 1.39 port.")
ET.SubElement(general, "VersionDescription").text = (
    "0.6.2.999: MediaPortal 1.39 port of TsBufferExtractor 0.6.2.0 (regeszter/TsBufferExtractor). "
    "HintPaths of both projects re-pointed to the 1.39 TV Server assemblies, .NET 4.0 -> 4.7.2, "
    "CompatibleVersion(\"1.39.0.0\", \"1.15.100.0\"), AnyCPU. Verified: both DLLs build with 0 errors "
    "and the plugin instantiates against the 1.39 TV Server libraries (TvServerProbe: Name "
    "TsBufferExtractor, Version 0.6.2.0, Author regeszter). No TV Server runtime test.")
ET.SubElement(general, "DevelopmentStatus").text = "Stable"
ET.SubElement(general, "OnlineLocation")
ET.SubElement(general, "ReleaseDate").text = "2026-12-15T00:00:00"
ET.SubElement(general, "Tags").text = "tvserver,timeshift,buffer,remoting"
ET.SubElement(general, "Location")
ET.SubElement(general, "PlatformCompatibility").text = "AnyCPU"

params = ET.SubElement(ET.SubElement(general, "Params"), "Items")
for name, value, kind in (("Icon", "", "File"), ("Online Icon", "", "String"),
                          ("Configuration file", "", "Template"),
                          ("Online Screenshots", "", "String"),
                          ("Force to uninstall on update", "no", "Bool")):
    param = ET.SubElement(params, "SectionParam", Name=name)
    ET.SubElement(param, "Value").text = value
    ET.SubElement(param, "ValueType").text = kind

items = ET.SubElement(ET.SubElement(root, "Groups"), "Items")
group = ET.SubElement(items, "GroupItem", Name="TVServer")
ET.SubElement(group, "ParentGroup")
ET.SubElement(group, "DisplayName").text = "TVServer"
ET.SubElement(group, "DefaulChecked").text = "true"
ET.SubElement(group, "Description").text = "TV Server plugin files (%TvServerPlugins%)"
file_items = ET.SubElement(ET.SubElement(group, "Files"), "Items")
for local, destination, _ in FILES:
    full = os.path.join(ROOT, local)
    assert os.path.exists(full), full
    item = ET.SubElement(file_items, "FileItem", InstallType="CopyFile", SystemFile="false", Modified="true")
    ET.SubElement(item, "Param1")
    ET.SubElement(item, "UpdateOption").text = "AlwaysOverwrite"
    ET.SubElement(item, "LocalFileName").text = "..\\" + local
    uid = uuid.uuid5(NS, local)
    ET.SubElement(item, "ZipFileName").text = "Installer{CopyFile}\\{%s}-%s" % (uid, os.path.basename(local))
    ET.SubElement(item, "DestinationFilename").text = destination

os.makedirs(os.path.dirname(OUT), exist_ok=True)
ET.ElementTree(root).write(OUT, encoding="utf-8", xml_declaration=True)
print("%d payload entries -> %s" % (len(FILES), OUT))
