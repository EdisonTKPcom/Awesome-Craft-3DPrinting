#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {}
for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t"):
    stars = int(r[1]) if len(r) > 1 and r[1] != "" else None
    forks = int(r[2]) if len(r) > 2 and r[2] != "" else None
    S[r[0]] = {
        "stars": stars,
        "forks": forks,
        "lic": r[3] if len(r) > 3 and r[3] else "none",
        "lang": r[4] if len(r) > 4 and r[4] else "none",
        "push": r[5] if len(r) > 5 else "",
        "archived": (r[6] == "1") if len(r) > 6 else False,
    }

LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = "2026-11-16"
ACTIVE_SINCE = "2026-10-17"
NO_SPDX = "GitHub reports no standard SPDX licence, so read the repository, including any licence files in the tree, before you use it."
NO_LIC = "GitHub reports no licence file, so read the repository before you use it."

C = [
    (
        "Slicers",
        None,
        [
            (
                "Bambu Studio",
                "bambulab/BambuStudio",
                "Slicing application for Bambu Lab and other FDM printers, with a project-based workflow and a graphical interface. It is based on PrusaSlicer.",
            ),
            (
                "Cura",
                "Ultimaker/Cura",
                "Slicer application, built on the Uranium framework, that prepares 3D models for FDM printers.",
            ),
            (
                "CuraEngine",
                "Ultimaker/CuraEngine",
                "Engine that converts 3D models into G-code for FDM printers, used by Cura.",
            ),
            (
                "Kiri:Moto",
                "gridspace/grid-apps",
                "Browser-based suite that includes Kiri:Moto, a slicer for 3D printing, CAM and laser work, and Mesh:Tool, a mesh editor.",
            ),
            (
                "MatterControl",
                "MatterHackers/MatterControl",
                "3D printing software for Windows, macOS and Linux, combining design, slicing and printer control. This snapshot last saw a push on 2026-03-04.",
            ),
            (
                "OrcaSlicer",
                "OrcaSlicer/OrcaSlicer",
                "G-code generator for FDM printers, including Bambu Lab, Prusa, Voron, VzBot, Rat Rig and Creality machines. An optional Bambu networking plugin is based on non-free libraries.",
            ),
            (
                "PrusaSlicer",
                "prusa3d/PrusaSlicer",
                "Slicer that turns 3D models into printing instructions for FDM and mSLA printers, including machines from Prusa and many other manufacturers. Originally based on Slic3r.",
            ),
            (
                "Slic3r",
                "slic3r/Slic3r",
                "Open-source toolpath generator for 3D printers, and the project PrusaSlicer and SuperSlicer were forked from. This snapshot last saw a push on 2022-10-28.",
            ),
            (
                "SuperSlicer",
                "supermerill/SuperSlicer",
                "PrusaSlicer fork that generates G-code for printers such as Prusa, Voron and Creality machines. This snapshot last saw a push on 2025-11-18.",
            ),
        ],
    ),
    (
        "Firmware",
        None,
        [
            (
                "Klipper",
                "Klipper3d/klipper",
                "3D printer firmware that combines a general-purpose computer with one or more microcontrollers.",
            ),
            (
                "Marlin",
                "MarlinFirmware/Marlin",
                "Firmware for RepRap 3D printers, written for both 8-bit and 32-bit microcontrollers, and used on many commercial machines.",
            ),
            (
                "Prusa Firmware",
                "prusa3d/Prusa-Firmware",
                "Firmware for the Original Prusa i3 MK3S, MK3, MK2.5S and MK2.5 printers. This snapshot last saw a push on 2025-08-19.",
            ),
            (
                "Prusa Firmware Buddy",
                "prusa3d/Prusa-Firmware-Buddy",
                "Firmware for Original Prusa printers based on 32-bit ARM microcontrollers, including the MINI, MK3.5, MK3.9, MK4, XL and CORE One. GitHub reports no standard SPDX licence: the source is licensed under GPL-3.0, while the graphics and design use CC BY-NC-SA 4.0, which is not an OSI licence.",
            ),
            (
                "Repetier Firmware",
                "repetier/Repetier-Firmware",
                "Firmware for Arduino-based RepRap 3D printers. The GitHub repository is archived. GitHub reports no licence file; the README states the project is licensed under GPL-3.0. This snapshot last saw a push on 2022-08-03.",
            ),
            (
                "RepRapFirmware",
                "Duet3D/RepRapFirmware",
                "Firmware for controlling 3D printers and related devices on ARM Cortex electronics, including ATSAM and SAME processors.",
            ),
            (
                "Smoothieware",
                "Smoothieware/Smoothieware",
                "Modular, open-source G-code interpreter and CNC controller written in C++, used as firmware for 3D printers and other machines.",
            ),
        ],
    ),
    (
        "Hosts and UIs",
        None,
        [
            (
                "Duet Web Control",
                "Duet3D/DuetWebControl",
                "Responsive web interface for RepRapFirmware, for controlling Duet-based 3D printer electronics from a browser.",
            ),
            (
                "Fluidd",
                "fluidd-core/fluidd",
                "Free and open-source Klipper web interface for managing a 3D printer.",
            ),
            (
                "KIAUH",
                "dw-0/kiauh",
                "Klipper Installation And Update Helper, a script that installs and updates Klipper, Moonraker, Mainsail, Fluidd, KlipperScreen and related components.",
            ),
            (
                "KlipperScreen",
                "KlipperScreen/KlipperScreen",
                "Touchscreen GUI that talks to Klipper through Moonraker, including support for switching between multiple printers.",
            ),
            (
                "Mainsail",
                "mainsail-crew/mainsail",
                "Lightweight, responsive web interface for managing and controlling 3D printers that run Klipper.",
            ),
            (
                "Moonraker",
                "Arksine/moonraker",
                "Python web server that exposes APIs so client applications can interact with Klipper.",
            ),
            (
                "OctoDash",
                "UnchartedBull/OctoDash",
                "Touchscreen dashboard for OctoPrint that uses the OctoPrint API and is intended to run on a Raspberry Pi attached to a printer.",
            ),
            (
                "OctoFarm",
                "OctoFarm/OctoFarm",
                "Web server and client that combines multiple OctoPrint instances into one interface for managing a printer farm. This snapshot last saw a push on 2022-10-07.",
            ),
            (
                "OctoPrint",
                "OctoPrint/OctoPrint",
                "Web interface for controlling and monitoring a 3D printer.",
            ),
            (
                "Printrun",
                "kliment/Printrun",
                "Suite of printer hosts, including Pronterface, a graphical host, Pronsole, a command-line host, and Printcore, a Python library for talking to RepRap machines.",
            ),
            (
                "PrusaLink",
                "prusa3d/Prusa-Link",
                "Compatibility layer between 8-bit Original Prusa printers (MK2.5, MK3 and related machines) and Prusa Connect, with a local web interface. " + NO_LIC,
            ),
            (
                "RatOS",
                "Rat-OS/RatOS",
                "Preconfigured Raspberry Pi image that aims to make it straightforward to run Klipper, Moonraker and Mainsail on a printer.",
            ),
            (
                "Spoolman",
                "Donkie/Spoolman",
                "Inventory service for keeping track of 3D-printer filament spools.",
            ),
        ],
    ),
    (
        "CAD and model tools",
        None,
        [
            (
                "BOSL2",
                "BelfrySCAD/BOSL2",
                "The Belfry OpenSCAD Library, v2, a library of shapes, masks and manipulators for OpenSCAD.",
            ),
            (
                "CadQuery",
                "CadQuery/cadquery",
                "Python parametric CAD scripting framework based on Open CASCADE Technology (OCCT). GitHub reports no standard SPDX licence: the LICENSE file is Apache License 2.0, so read the repository, including any third-party terms, before you use it.",
            ),
            (
                "FreeCAD",
                "FreeCAD/FreeCAD",
                "Official source tree of FreeCAD, a multiplatform parametric 3D modeller.",
            ),
            (
                "Meshroom",
                "alicevision/Meshroom",
                "Open-source, node-based visual programming framework for building data-processing pipelines, commonly used for photogrammetry and 3D reconstruction. GitHub reports no standard SPDX licence: COPYING.md states that Meshroom is licensed under MPL-2.0, with third-party components under their own terms.",
            ),
            (
                "NopSCADlib",
                "nophead/NopSCADlib",
                "OpenSCAD library of parts, and a framework for making projects, aimed at 3D printers and electronics enclosures.",
            ),
            (
                "OpenJSCAD",
                "jscad/OpenJSCAD.org",
                "Modular browser and command-line tools for creating parametric 2D and 3D designs with JavaScript, including models ready to print.",
            ),
            (
                "OpenSCAD",
                "openscad/openscad",
                "Software for creating solid 3D CAD objects from a textual description, with a focus on the CAD aspects of modelling. GitHub reports no standard SPDX licence: the COPYING file is GNU GPL v2, with a special exception for linking against CGAL.",
            ),
            (
                "SolveSpace",
                "solvespace/solvespace",
                "Parametric 2D/3D CAD tool.",
            ),
        ],
    ),
    (
        "Mesh repair",
        None,
        [
            (
                "ADMesh",
                "admesh/admesh",
                "Command-line tool and C library for processing triangulated solid meshes in STL format, including checks and repairs. The README states that no further feature development will be done, though bug fixes are still accepted. This snapshot last saw a push on 2026-02-20.",
            ),
            (
                "MeshFix",
                "MarcoAttene/MeshFix-V2.1",
                "Converts a raw digitised polygon mesh to a clean mesh, repairing holes, self-intersections, degenerate and non-manifold elements. " + NO_LIC,
            ),
            (
                "MeshLab",
                "cnr-isti-vclab/meshlab",
                "Open-source system for processing and editing 3D triangular meshes.",
            ),
            (
                "Trimesh",
                "mikedh/trimesh",
                "Python library for loading and using triangular meshes, with an emphasis on watertight surfaces.",
            ),
        ],
    ),
    (
        "Printer designs",
        None,
        [
            (
                "Hangprinter",
                "tobbelobb/hangprinter",
                "A RepRap hanging from the ceiling. This snapshot last saw a push on 2025-01-14.",
            ),
            (
                "Happy Hare",
                "moggieuk/Happy-Hare",
                "Universal automated filament changer and MMU driver for Klipper, with support for ERCF, Tradrack, Box Turtle, Night Owl and other units.",
            ),
            (
                "HevORT",
                "MirageC79/HevORT",
                "Open-source design for an advanced DIY FDM 3D printer. This snapshot last saw a push on 2024-09-18.",
            ),
            (
                "Jubilee",
                "machineagency/jubilee",
                "Open-source, extensible multi-tool motion platform that runs G-code, configured out of the box for multimaterial 3D printing. " + NO_SPDX + " This snapshot last saw a push on 2023-01-05.",
            ),
            (
                "Original Prusa i3",
                "prusa3d/Original-Prusa-i3",
                "Open-hardware printed parts and design files for the Original Prusa i3, a RepRap-derived printer. This snapshot last saw a push on 2022-11-14.",
            ),
            (
                "Rat Rig V-Core 3",
                "Rat-Rig/V-Core-3",
                "Design files for the Rat Rig V-Core 3 CoreXY 3D printer. GitHub reports no standard SPDX licence: the LICENSE file is CC BY-NC-SA 4.0, which is not an OSI licence. This snapshot last saw a push on 2023-07-25.",
            ),
            (
                "Voron 0",
                "VoronDesign/Voron-0",
                "Compact CoreXY 3D printer design from Voron Design.",
            ),
            (
                "Voron 2",
                "VoronDesign/Voron-2",
                "Enclosed CoreXY 3D printer design from Voron Design.",
            ),
            (
                "Voron Stealthburner",
                "VoronDesign/Voron-Stealthburner",
                "Toolhead used across several Voron printer designs.",
            ),
            (
                "Voron Trident",
                "VoronDesign/Voron-Trident",
                "CoreXY 3D printer design from Voron Design, typically built in 250, 300 or 350 mm sizes. GitHub reports no standard SPDX licence; a GNU GPL v3 file is in the tree.",
            ),
            (
                "VzBot Vz330",
                "VzBoT3D/VzBoT-Vz330",
                "High-speed, moderately sized 3D printer design, originally based on a TronXY X5S or X5SA CoreXY frame and adaptable to other 2020 extrusion frames. " + NO_LIC + " This snapshot last saw a push on 2025-10-08.",
            ),
        ],
    ),
    (
        "Resin",
        None,
        [
            (
                "Photon File Validator",
                "Photonsters/PhotonFileValidator",
                "File viewer for Anycubic Photon sliced files (*.photon and *.cbddlp) that shows preview images, print information and layer issues such as overhangs and islands. The GitHub repository is archived. This snapshot last saw a push on 2021-10-12.",
            ),
            (
                "Prusa Firmware SL1",
                "prusa3d/Prusa-Firmware-SL1",
                "Yocto-based build environment for the GNU/Linux OS used on Original Prusa SL1 resin printers. This snapshot last saw a push on 2024-06-03.",
            ),
            (
                "UVtools",
                "sn4k3/UVtools",
                "Tools for MSLA and DLP print files, including layer analysis, calibration, repair, conversion and manipulation.",
            ),
        ],
    ),
    (
        "AI print-failure detection",
        None,
        [
            (
                "Obico",
                "TheSpaghettiDetective/obico-server",
                "Everything needed to run a self-hosted Obico Server, a smart 3D printing platform with AI print-failure detection based on a deep-learning model.",
            ),
            (
                "Obico for Klipper",
                "TheSpaghettiDetective/moonraker-obico",
                "Moonraker plugin that connects a Klipper-based 3D printer to Obico.",
            ),
            (
                "Obico for OctoPrint",
                "TheSpaghettiDetective/OctoPrint-Obico",
                "OctoPrint plugin that connects a printer to an Obico Server, which can be self-hosted from the Obico Server repository.",
            ),
        ],
    ),
]

INTRO = {
    "Slicers": "Tools that turn a 3D model into printer instructions, usually G-code for FDM machines or layer images for resin printers.\n",
    "Firmware": "Firmware that runs on the printer, or on a host computer talking to the printer's microcontroller.\n",
    "Hosts and UIs": "Web interfaces, operator dashboards, installation helpers and printer-farm or filament-inventory tools.\n",
    "CAD and model tools": "Open-source CAD, parametric modelling and photogrammetry tools commonly used to design or capture parts for 3D printing. Some of these also appear in Awesome Craft Creative.\n",
    "Mesh repair": "Libraries and applications for inspecting, cleaning and repairing triangle meshes before slicing.\n",
    "Printer designs": "Published open-source 3D printer designs, toolheads and related motion or MMU software.\n",
    "Resin": "Firmware and utilities for masked SLA and DLP resin printers. PrusaSlicer, listed under Slicers, also generates instructions for mSLA machines.\n",
    "AI print-failure detection": "Obico, a self-hosted platform that watches a print for failures, and the plugins that connect it to Klipper and OctoPrint.\n",
}

CATS = []
seen = set()
for n, _, _ in C:
    if n not in seen:
        CATS.append(n)
        seen.add(n)

RELATED = [
    ("Awesome Craft", "Awesome-Craft", "A curated list of open-source, self-hostable alternatives to popular SaaS tools."),
    ("Awesome Craft Agents", "Awesome-Craft-Agents", "A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs."),
    ("Awesome Craft AI", "Awesome-Craft-AI", "A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure."),
    ("Awesome Craft BSC", "Awesome-Craft-BSC", "A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB."),
    ("Awesome Craft Creative", "Awesome-Craft-Creative", "A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design."),
    ("Awesome Craft CUDA", "Awesome-Craft-CUDA", "A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects."),
    ("Awesome Craft DeepSeek", "Awesome-Craft-DeepSeek", "A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models."),
    ("Awesome Craft DevOps", "Awesome-Craft-DevOps", "A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools."),
    ("Awesome Craft DNA", "Awesome-Craft-DNA", "A curated list of open-source tools for DNA, genomics and synthetic biology."),
    ("Awesome Craft Ethereum", "Awesome-Craft-Ethereum", "A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools."),
    ("Awesome Craft EV", "Awesome-Craft-EV", "A curated list of open-source software and hardware for electric vehicles and charging."),
    ("Awesome Craft Hardware", "Awesome-Craft-Hardware", "A curated list of open-source tools for PCB, FPGA, ASIC and chip design."),
    ("Awesome Craft Hyperliquid", "Awesome-Craft-Hyperliquid", "A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem."),
    ("Awesome Craft Jarvis", "Awesome-Craft-Jarvis", "A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory."),
    ("Awesome Craft Malaysia", "Awesome-Craft-Malaysia", "A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately."),
    ("Awesome Craft Mars", "Awesome-Craft-Mars", "A curated list of open-source tools and open data for Mars missions and settlement planning."),
    ("Awesome Craft Neuro", "Awesome-Craft-Neuro", "A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology."),
    ("Awesome Craft Robotics", "Awesome-Craft-Robotics", "A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware."),
    ("Awesome Craft SecondBrain", "Awesome-Craft-SecondBrain", "A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs."),
    ("Awesome Craft Solana", "Awesome-Craft-Solana", "A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries."),
    ("Awesome Craft Space", "Awesome-Craft-Space", "A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more."),
    ("Awesome Craft Starlink", "Awesome-Craft-Starlink", "A curated list of open-source tools for Starlink and other LEO satellite internet systems."),
    ("Awesome Craft Web3", "Awesome-Craft-Web3", "A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure."),
]


def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-").replace(":", "")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


def item_url(repo):
    return f"https://github.com/{repo}"


def star_badge(repo):
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat-square&label=%E2%AD%90)"


tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

# Alphabetical check within each category
for n, _, ts in C:
    names = [t[0].lower() for t in ts]
    if names != sorted(names):
        raise SystemExit(f"not alphabetical in {n}: {names}")

starred = [t for t in tools if S[t[1]]["stars"] is not None]
forked = [t for t in tools if S[t[1]]["forks"] is not None]
tot = sum(S[t[1]]["stars"] for t in starred)
forks = sum(S[t[1]]["forks"] for t in forked)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
dated = [t for t in tools if S[t[1]]["push"]]
active = sum(1 for t in dated if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)
no_stars = [t[1] for t in tools if S[t[1]]["stars"] is None]
no_forks = [t[1] for t in tools if S[t[1]]["forks"] is None]
no_push = [t[1] for t in tools if not S[t[1]]["push"]]
archived = [t for t in tools if S[t[1]]["archived"]]

o = []
o.append(
    f"""<div align="center">

# Awesome Craft 3DPrinting [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.

<img src="assets/craft-3dprinting.svg" alt="Pixel-art workshop with a Cartesian 3D printer, a filament spool, a printed part on the bed and a small control box, labelled CRAFT 3DPRINTING" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-3DPrinting?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-3DPrinting?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting/commits/main)

</div>

Open-source tools can now cover a large part of a 3D printing workflow: slicers, printer firmware, hosts and operator UIs, CAD and model tools, mesh repair, published printer designs, resin and MSLA utilities, and AI print-failure detection. Every GitHub entry below was checked on {AS}. Check each project's licence before you flash firmware, share a model or connect a printer to a host.

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]
o.append("\n## Dashboard\n")
o.append(
    f"""<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(dated)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted ({len(starred)} of {len(tools)} entries for stars, {len(forked)} of {len(tools)} for forks).
- Pushed in the last 30 days ({estimate(f"{active}/{len(dated)}")}) is an {estimate("ESTIMATE")}: the number of listed entries whose FACT last-push date is on or after {ACTIVE_SINCE}. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)
top = sorted(starred, key=lambda t: -S[t[1]]["stars"])[:10]
mx = S[top[0][1]]["stars"]
o.append(
    '### 🏆 Leaderboard\n\nStar counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n\n<table>\n<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>'
)
for i, t in enumerate(top, 1):
    s = S[t[1]]["stars"]
    bar = "█" * max(1, round(s / mx * 20))
    medal = ["🥇", "🥈", "🥉"][i - 1] if i < 4 else i
    o.append(
        f'<tr><td align="center">{medal}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td><td align="right">{fact(k(s))}</td><td><code>{bar}</code></td></tr>'
    )
o.append("</table>\n")
o.append("\n### Stars by category\n")
o.append(
    "These category totals are ESTIMATE sums of the per-repository FACT star counts.\n\n```mermaid\npie showData\n    title Combined GitHub stars by category"
)
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts if S[t[1]]["stars"] is not None]
    o.append(f'    "{n}" : {sum(S[t[1]]["stars"] for t in sub)}')
o.append("```\n")
lc = {}
for t in tools:
    L = LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"])
    lc[L] = lc.get(L, 0) + 1
o.append(
    "### Licences\n\n"
    + " ".join(
        f"![{L}](https://img.shields.io/badge/{U.quote(str(L).replace('-', '--'))}-{c}-64748b?style=flat-square)"
        for L, c in sorted(lc.items(), key=lambda x: -x[1])
    )
    + "\n\nThese badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "
    + '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    + "Where a licence file in the tree could be read, the entry text names it. "
    + "Read each project licence before you flash firmware, share a model or connect a printer to a host.\n"
)

i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n])
    while True:
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(f"- [{t[0]}]({item_url(t[1])}) - {desc} {star_badge(t[1])}")
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    "[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-3DPrinting&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-3DPrinting&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(dated)} cats={n_cats}"
)
print("no_stars", no_stars, "no_forks", no_forks, "no_push", no_push)
print("archived", [t[1] for t in archived])
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    print(f"  {n}: {len(sub)}  stars={sub_stars}")
print("languages:", ", ".join(langs))
print("licences:", lc)
