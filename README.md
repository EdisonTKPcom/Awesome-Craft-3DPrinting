<div align="center">

# Awesome Craft 3DPrinting [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.

<img src="assets/craft-3dprinting.svg" alt="Pixel-art workshop with a Cartesian 3D printer, a filament spool, a printed part on the bed and a small control box, labelled CRAFT 3DPRINTING" width="100%">

![Tools](https://img.shields.io/badge/tools-58-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-8-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-221.9k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-3DPrinting?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-3DPrinting?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting/commits/main)

</div>

Open-source tools can now cover a large part of a 3D printing workflow: slicers, printer firmware, hosts and operator UIs, CAD and model tools, mesh repair, published printer designs, resin and MSLA utilities, and AI print-failure detection. Every GitHub entry below was checked on 2026-11-16. Check each project's licence before you flash firmware, share a model or connect a printer to a host.

## Contents

- [Dashboard](#dashboard)
- [Slicers](#slicers)
- [Firmware](#firmware)
- [Hosts and UIs](#hosts-and-uis)
- [CAD and model tools](#cad-and-model-tools)
- [Mesh repair](#mesh-repair)
- [Printer designs](#printer-designs)
- [Resin](#resin)
- [AI print-failure detection](#ai-print-failure-detection)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">58</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">8</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">221.9k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">66.6k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">36/58</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">14</span></h2>languages</td>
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

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-16. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-16. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-16. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">221.9k</span>) and combined forks (<span class="ev-est">66.6k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (58 of 58 entries for stars, 58 of 58 for forks).
- Pushed in the last 30 days (<span class="ev-est">36/58</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-17. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>FreeCAD</b></td><td>CAD and model tools</td><td align="right"><span class="ev-fact">35.5k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>Marlin</b></td><td>Firmware</td><td align="right"><span class="ev-fact">17.7k</span></td><td><code>██████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>OrcaSlicer</b></td><td>Slicers</td><td align="right"><span class="ev-fact">16.5k</span></td><td><code>█████████</code></td></tr>
<tr><td align="center">4</td><td><b>Meshroom</b></td><td>CAD and model tools</td><td align="right"><span class="ev-fact">13.1k</span></td><td><code>███████</code></td></tr>
<tr><td align="center">5</td><td><b>Klipper</b></td><td>Firmware</td><td align="right"><span class="ev-fact">12.1k</span></td><td><code>███████</code></td></tr>
<tr><td align="center">6</td><td><b>OpenSCAD</b></td><td>CAD and model tools</td><td align="right"><span class="ev-fact">10.7k</span></td><td><code>██████</code></td></tr>
<tr><td align="center">7</td><td><b>PrusaSlicer</b></td><td>Slicers</td><td align="right"><span class="ev-fact">9.5k</span></td><td><code>█████</code></td></tr>
<tr><td align="center">8</td><td><b>OctoPrint</b></td><td>Hosts and UIs</td><td align="right"><span class="ev-fact">9.2k</span></td><td><code>█████</code></td></tr>
<tr><td align="center">9</td><td><b>Cura</b></td><td>Slicers</td><td align="right"><span class="ev-fact">7.1k</span></td><td><code>████</code></td></tr>
<tr><td align="center">10</td><td><b>CadQuery</b></td><td>CAD and model tools</td><td align="right"><span class="ev-fact">6.1k</span></td><td><code>███</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Slicers" : 49664
    "Firmware" : 36774
    "Hosts and UIs" : 28759
    "CAD and model tools" : 77021
    "Mesh repair" : 10379
    "Printer designs" : 15076
    "Resin" : 1995
    "AI print-failure detection" : 2263
```

### Licences

![GPL-3.0](https://img.shields.io/badge/GPL--3.0-21-64748b?style=flat-square) ![AGPL-3.0](https://img.shields.io/badge/AGPL--3.0-13-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-6-64748b?style=flat-square) ![MIT](https://img.shields.io/badge/MIT-5-64748b?style=flat-square) ![None](https://img.shields.io/badge/None-5-64748b?style=flat-square) ![GPL-2.0](https://img.shields.io/badge/GPL--2.0-3-64748b?style=flat-square) ![BSD-2-Clause](https://img.shields.io/badge/BSD--2--Clause-2-64748b?style=flat-square) ![LGPL-3.0](https://img.shields.io/badge/LGPL--3.0-1-64748b?style=flat-square) ![Apache-2.0](https://img.shields.io/badge/Apache--2.0-1-64748b?style=flat-square) ![LGPL-2.1](https://img.shields.io/badge/LGPL--2.1-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you flash firmware, share a model or connect a printer to a host.

## Slicers

Tools that turn a 3D model into printer instructions, usually G-code for FDM machines or layer images for resin printers.

- [Bambu Studio](https://github.com/bambulab/BambuStudio) - Slicing application for Bambu Lab and other FDM printers, with a project-based workflow and a graphical interface. It is based on PrusaSlicer. ![Stars](https://img.shields.io/github/stars/bambulab/BambuStudio?style=flat-square&label=%E2%AD%90)
- [Cura](https://github.com/Ultimaker/Cura) - Slicer application, built on the Uranium framework, that prepares 3D models for FDM printers. ![Stars](https://img.shields.io/github/stars/Ultimaker/Cura?style=flat-square&label=%E2%AD%90)
- [CuraEngine](https://github.com/Ultimaker/CuraEngine) - Engine that converts 3D models into G-code for FDM printers, used by Cura. ![Stars](https://img.shields.io/github/stars/Ultimaker/CuraEngine?style=flat-square&label=%E2%AD%90)
- [Kiri:Moto](https://github.com/gridspace/grid-apps) - Browser-based suite that includes Kiri:Moto, a slicer for 3D printing, CAM and laser work, and Mesh:Tool, a mesh editor. ![Stars](https://img.shields.io/github/stars/gridspace/grid-apps?style=flat-square&label=%E2%AD%90)
- [MatterControl](https://github.com/MatterHackers/MatterControl) - 3D printing software for Windows, macOS and Linux, combining design, slicing and printer control. This snapshot last saw a push on 2026-03-04. ![Stars](https://img.shields.io/github/stars/MatterHackers/MatterControl?style=flat-square&label=%E2%AD%90)
- [OrcaSlicer](https://github.com/OrcaSlicer/OrcaSlicer) - G-code generator for FDM printers, including Bambu Lab, Prusa, Voron, VzBot, Rat Rig and Creality machines. An optional Bambu networking plugin is based on non-free libraries. ![Stars](https://img.shields.io/github/stars/OrcaSlicer/OrcaSlicer?style=flat-square&label=%E2%AD%90)
- [PrusaSlicer](https://github.com/prusa3d/PrusaSlicer) - Slicer that turns 3D models into printing instructions for FDM and mSLA printers, including machines from Prusa and many other manufacturers. Originally based on Slic3r. ![Stars](https://img.shields.io/github/stars/prusa3d/PrusaSlicer?style=flat-square&label=%E2%AD%90)
- [Slic3r](https://github.com/slic3r/Slic3r) - Open-source toolpath generator for 3D printers, and the project PrusaSlicer and SuperSlicer were forked from. This snapshot last saw a push on 2022-10-28. Stale: last push 2024-06-18, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/slic3r/Slic3r?style=flat-square&label=%E2%AD%90)
- [SuperSlicer](https://github.com/supermerill/SuperSlicer) - PrusaSlicer fork that generates G-code for printers such as Prusa, Voron and Creality machines. This snapshot last saw a push on 2025-11-18. ![Stars](https://img.shields.io/github/stars/supermerill/SuperSlicer?style=flat-square&label=%E2%AD%90)

## Firmware

Firmware that runs on the printer, or on a host computer talking to the printer's microcontroller.

- [Klipper](https://github.com/Klipper3d/klipper) - 3D printer firmware that combines a general-purpose computer with one or more microcontrollers. ![Stars](https://img.shields.io/github/stars/Klipper3d/klipper?style=flat-square&label=%E2%AD%90)
- [Marlin](https://github.com/MarlinFirmware/Marlin) - Firmware for RepRap 3D printers, written for both 8-bit and 32-bit microcontrollers, and used on many commercial machines. ![Stars](https://img.shields.io/github/stars/MarlinFirmware/Marlin?style=flat-square&label=%E2%AD%90)
- [Prusa Firmware](https://github.com/prusa3d/Prusa-Firmware) - Firmware for the Original Prusa i3 MK3S, MK3, MK2.5S and MK2.5 printers. This snapshot last saw a push on 2025-08-19. Stale: last push 2025-08-19, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/prusa3d/Prusa-Firmware?style=flat-square&label=%E2%AD%90)
- [Prusa Firmware Buddy](https://github.com/prusa3d/Prusa-Firmware-Buddy) - Firmware for Original Prusa printers based on 32-bit ARM microcontrollers, including the MINI, MK3.5, MK3.9, MK4, XL and CORE One. GitHub reports no standard SPDX licence: the source is licensed under GPL-3.0, while the graphics and design use CC BY-NC-SA 4.0, which is not an OSI licence. ![Stars](https://img.shields.io/github/stars/prusa3d/Prusa-Firmware-Buddy?style=flat-square&label=%E2%AD%90)
- [Repetier Firmware](https://github.com/repetier/RepetierFirmware) - Firmware for Arduino-based RepRap 3D printers. The GitHub repository is archived. GitHub reports no licence file; the README states the project is licensed under GPL-3.0. This snapshot last saw a push on 2022-08-03. ![Stars](https://img.shields.io/github/stars/repetier/RepetierFirmware?style=flat-square&label=%E2%AD%90)
- [RepRapFirmware](https://github.com/Duet3D/RepRapFirmware) - Firmware for controlling 3D printers and related devices on ARM Cortex electronics, including ATSAM and SAME processors. ![Stars](https://img.shields.io/github/stars/Duet3D/RepRapFirmware?style=flat-square&label=%E2%AD%90)
- [Smoothieware](https://github.com/Smoothieware/Smoothieware) - Modular, open-source G-code interpreter and CNC controller written in C++, used as firmware for 3D printers and other machines. ![Stars](https://img.shields.io/github/stars/Smoothieware/Smoothieware?style=flat-square&label=%E2%AD%90)

## Hosts and UIs

Web interfaces, operator dashboards, installation helpers and printer-farm or filament-inventory tools.

- [Duet Web Control](https://github.com/Duet3D/DuetWebControl) - Responsive web interface for RepRapFirmware, for controlling Duet-based 3D printer electronics from a browser. ![Stars](https://img.shields.io/github/stars/Duet3D/DuetWebControl?style=flat-square&label=%E2%AD%90)
- [Fluidd](https://github.com/fluidd-core/fluidd) - Free and open-source Klipper web interface for managing a 3D printer. ![Stars](https://img.shields.io/github/stars/fluidd-core/fluidd?style=flat-square&label=%E2%AD%90)
- [KIAUH](https://github.com/dw-0/kiauh) - Klipper Installation And Update Helper, a script that installs and updates Klipper, Moonraker, Mainsail, Fluidd, KlipperScreen and related components. ![Stars](https://img.shields.io/github/stars/dw-0/kiauh?style=flat-square&label=%E2%AD%90)
- [KlipperScreen](https://github.com/KlipperScreen/KlipperScreen) - Touchscreen GUI that talks to Klipper through Moonraker, including support for switching between multiple printers. ![Stars](https://img.shields.io/github/stars/KlipperScreen/KlipperScreen?style=flat-square&label=%E2%AD%90)
- [Mainsail](https://github.com/mainsail-crew/mainsail) - Lightweight, responsive web interface for managing and controlling 3D printers that run Klipper. ![Stars](https://img.shields.io/github/stars/mainsail-crew/mainsail?style=flat-square&label=%E2%AD%90)
- [Moonraker](https://github.com/Arksine/moonraker) - Python web server that exposes APIs so client applications can interact with Klipper. ![Stars](https://img.shields.io/github/stars/Arksine/moonraker?style=flat-square&label=%E2%AD%90)
- [OctoDash](https://github.com/UnchartedBull/OctoDash) - Touchscreen dashboard for OctoPrint that uses the OctoPrint API and is intended to run on a Raspberry Pi attached to a printer. ![Stars](https://img.shields.io/github/stars/UnchartedBull/OctoDash?style=flat-square&label=%E2%AD%90)
- [OctoFarm](https://github.com/OctoFarm/OctoFarm) - Web server and client that combines multiple OctoPrint instances into one interface for managing a printer farm. This snapshot last saw a push on 2022-10-07. Stale: last push 2023-05-19, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/OctoFarm/OctoFarm?style=flat-square&label=%E2%AD%90)
- [OctoPrint](https://github.com/OctoPrint/OctoPrint) - Web interface for controlling and monitoring a 3D printer. ![Stars](https://img.shields.io/github/stars/OctoPrint/OctoPrint?style=flat-square&label=%E2%AD%90)
- [Printrun](https://github.com/kliment/Printrun) - Suite of printer hosts, including Pronterface, a graphical host, Pronsole, a command-line host, and Printcore, a Python library for talking to RepRap machines. ![Stars](https://img.shields.io/github/stars/kliment/Printrun?style=flat-square&label=%E2%AD%90)
- [PrusaLink](https://github.com/prusa3d/Prusa-Link) - Compatibility layer between 8-bit Original Prusa printers (MK2.5, MK3 and related machines) and Prusa Connect, with a local web interface. GitHub reports no licence file, so read the repository before you use it. ![Stars](https://img.shields.io/github/stars/prusa3d/Prusa-Link?style=flat-square&label=%E2%AD%90)
- [RatOS](https://github.com/Rat-OS/RatOS) - Preconfigured Raspberry Pi image that aims to make it straightforward to run Klipper, Moonraker and Mainsail on a printer. ![Stars](https://img.shields.io/github/stars/Rat-OS/RatOS?style=flat-square&label=%E2%AD%90)
- [Spoolman](https://github.com/Donkie/Spoolman) - Inventory service for keeping track of 3D-printer filament spools. ![Stars](https://img.shields.io/github/stars/Donkie/Spoolman?style=flat-square&label=%E2%AD%90)

## CAD and model tools

Open-source CAD, parametric modelling and photogrammetry tools commonly used to design or capture parts for 3D printing. Some of these also appear in Awesome Craft Creative.

- [BOSL2](https://github.com/BelfrySCAD/BOSL2) - The Belfry OpenSCAD Library, v2, a library of shapes, masks and manipulators for OpenSCAD. ![Stars](https://img.shields.io/github/stars/BelfrySCAD/BOSL2?style=flat-square&label=%E2%AD%90)
- [CadQuery](https://github.com/CadQuery/cadquery) - Python parametric CAD scripting framework based on Open CASCADE Technology (OCCT). GitHub reports no standard SPDX licence: the LICENSE file is Apache License 2.0, so read the repository, including any third-party terms, before you use it. ![Stars](https://img.shields.io/github/stars/CadQuery/cadquery?style=flat-square&label=%E2%AD%90)
- [FreeCAD](https://github.com/FreeCAD/FreeCAD) - Official source tree of FreeCAD, a multiplatform parametric 3D modeller. ![Stars](https://img.shields.io/github/stars/FreeCAD/FreeCAD?style=flat-square&label=%E2%AD%90)
- [Meshroom](https://github.com/alicevision/Meshroom) - Open-source, node-based visual programming framework for building data-processing pipelines, commonly used for photogrammetry and 3D reconstruction. GitHub reports no standard SPDX licence: COPYING.md states that Meshroom is licensed under MPL-2.0, with third-party components under their own terms. ![Stars](https://img.shields.io/github/stars/alicevision/Meshroom?style=flat-square&label=%E2%AD%90)
- [NopSCADlib](https://github.com/nophead/NopSCADlib) - OpenSCAD library of parts, and a framework for making projects, aimed at 3D printers and electronics enclosures. ![Stars](https://img.shields.io/github/stars/nophead/NopSCADlib?style=flat-square&label=%E2%AD%90)
- [OpenJSCAD](https://github.com/jscad/OpenJSCAD.org) - Modular browser and command-line tools for creating parametric 2D and 3D designs with JavaScript, including models ready to print. ![Stars](https://img.shields.io/github/stars/jscad/OpenJSCAD.org?style=flat-square&label=%E2%AD%90)
- [OpenSCAD](https://github.com/openscad/openscad) - Software for creating solid 3D CAD objects from a textual description, with a focus on the CAD aspects of modelling. GitHub reports no standard SPDX licence: the COPYING file is GNU GPL v2, with a special exception for linking against CGAL. ![Stars](https://img.shields.io/github/stars/openscad/openscad?style=flat-square&label=%E2%AD%90)
- [SolveSpace](https://github.com/solvespace/solvespace) - Parametric 2D/3D CAD tool. ![Stars](https://img.shields.io/github/stars/solvespace/solvespace?style=flat-square&label=%E2%AD%90)

## Mesh repair

Libraries and applications for inspecting, cleaning and repairing triangle meshes before slicing.

- [ADMesh](https://github.com/admesh/admesh) - Command-line tool and C library for processing triangulated solid meshes in STL format, including checks and repairs. The README states that no further feature development will be done, though bug fixes are still accepted. This snapshot last saw a push on 2026-02-20. ![Stars](https://img.shields.io/github/stars/admesh/admesh?style=flat-square&label=%E2%AD%90)
- [MeshFix](https://github.com/MarcoAttene/MeshFix-V2.1) - Converts a raw digitised polygon mesh to a clean mesh, repairing holes, self-intersections, degenerate and non-manifold elements. GitHub reports no licence file, so read the repository before you use it. ![Stars](https://img.shields.io/github/stars/MarcoAttene/MeshFix-V2.1?style=flat-square&label=%E2%AD%90)
- [MeshLab](https://github.com/cnr-isti-vclab/meshlab) - Open-source system for processing and editing 3D triangular meshes. ![Stars](https://img.shields.io/github/stars/cnr-isti-vclab/meshlab?style=flat-square&label=%E2%AD%90)
- [Trimesh](https://github.com/mikedh/trimesh) - Python library for loading and using triangular meshes, with an emphasis on watertight surfaces. ![Stars](https://img.shields.io/github/stars/mikedh/trimesh?style=flat-square&label=%E2%AD%90)

## Printer designs

Published open-source 3D printer designs, toolheads and related motion or MMU software.

- [Hangprinter](https://github.com/tobbelobb/hangprinter) - A RepRap hanging from the ceiling. This snapshot last saw a push on 2025-01-14. ![Stars](https://img.shields.io/github/stars/tobbelobb/hangprinter?style=flat-square&label=%E2%AD%90)
- [Happy Hare](https://github.com/moggieuk/Happy-Hare) - Universal automated filament changer and MMU driver for Klipper, with support for ERCF, Tradrack, Box Turtle, Night Owl and other units. ![Stars](https://img.shields.io/github/stars/moggieuk/Happy-Hare?style=flat-square&label=%E2%AD%90)
- [HevORT](https://github.com/MirageC79/HevORT) - Open-source design for an advanced DIY FDM 3D printer. This snapshot last saw a push on 2024-09-18. Stale: last push 2024-09-18, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/MirageC79/HevORT?style=flat-square&label=%E2%AD%90)
- [Jubilee](https://github.com/machineagency/jubilee) - Open-source, extensible multi-tool motion platform that runs G-code, configured out of the box for multimaterial 3D printing. GitHub reports no standard SPDX licence, so read the repository, including any licence files in the tree, before you use it. This snapshot last saw a push on 2023-01-05. Stale: last push 2024-05-12, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/machineagency/jubilee?style=flat-square&label=%E2%AD%90)
- [Original Prusa i3](https://github.com/prusa3d/Original-Prusa-i3) - Open-hardware printed parts and design files for the Original Prusa i3, a RepRap-derived printer. This snapshot last saw a push on 2022-11-14. Stale: last push 2024-03-10, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/prusa3d/Original-Prusa-i3?style=flat-square&label=%E2%AD%90)
- [Rat Rig V-Core 3](https://github.com/Rat-Rig/V-Core-3) - Design files for the Rat Rig V-Core 3 CoreXY 3D printer. GitHub reports no standard SPDX licence: the LICENSE file is CC BY-NC-SA 4.0, which is not an OSI licence. This snapshot last saw a push on 2023-07-25. Stale: last push 2023-08-23, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/Rat-Rig/V-Core-3?style=flat-square&label=%E2%AD%90)
- [Voron 0](https://github.com/VoronDesign/Voron-0) - Compact CoreXY 3D printer design from Voron Design. ![Stars](https://img.shields.io/github/stars/VoronDesign/Voron-0?style=flat-square&label=%E2%AD%90)
- [Voron 2](https://github.com/VoronDesign/Voron-2) - Enclosed CoreXY 3D printer design from Voron Design. ![Stars](https://img.shields.io/github/stars/VoronDesign/Voron-2?style=flat-square&label=%E2%AD%90)
- [Voron Stealthburner](https://github.com/VoronDesign/Voron-Stealthburner) - Toolhead used across several Voron printer designs. ![Stars](https://img.shields.io/github/stars/VoronDesign/Voron-Stealthburner?style=flat-square&label=%E2%AD%90)
- [Voron Trident](https://github.com/VoronDesign/Voron-Trident) - CoreXY 3D printer design from Voron Design, typically built in 250, 300 or 350 mm sizes. GitHub reports no standard SPDX licence; a GNU GPL v3 file is in the tree. ![Stars](https://img.shields.io/github/stars/VoronDesign/Voron-Trident?style=flat-square&label=%E2%AD%90)
- [VzBot Vz330](https://github.com/VzBoT3D/VzBoT-Vz330) - High-speed, moderately sized 3D printer design, originally based on a TronXY X5S or X5SA CoreXY frame and adaptable to other 2020 extrusion frames. GitHub reports no licence file, so read the repository before you use it. This snapshot last saw a push on 2025-10-08. Stale: last push 2025-10-08, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/VzBoT3D/VzBoT-Vz330?style=flat-square&label=%E2%AD%90)

## Resin

Firmware and utilities for masked SLA and DLP resin printers. PrusaSlicer, listed under Slicers, also generates instructions for mSLA machines.

- [Photon File Validator](https://github.com/Photonsters/PhotonFileValidator) - File viewer for Anycubic Photon sliced files (*.photon and *.cbddlp) that shows preview images, print information and layer issues such as overhangs and islands. The GitHub repository is archived. This snapshot last saw a push on 2021-10-12. ![Stars](https://img.shields.io/github/stars/Photonsters/PhotonFileValidator?style=flat-square&label=%E2%AD%90)
- [Prusa Firmware SL1](https://github.com/prusa3d/Prusa-Firmware-SL1) - Yocto-based build environment for the GNU/Linux OS used on Original Prusa SL1 resin printers. This snapshot last saw a push on 2024-06-03. Stale: last push 2025-03-11, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/prusa3d/Prusa-Firmware-SL1?style=flat-square&label=%E2%AD%90)
- [UVtools](https://github.com/sn4k3/UVtools) - Tools for MSLA and DLP print files, including layer analysis, calibration, repair, conversion and manipulation. ![Stars](https://img.shields.io/github/stars/sn4k3/UVtools?style=flat-square&label=%E2%AD%90)

## AI print-failure detection

Obico, a self-hosted platform that watches a print for failures, and the plugins that connect it to Klipper and OctoPrint.

- [Obico](https://github.com/TheSpaghettiDetective/obico-server) - Everything needed to run a self-hosted Obico Server, a smart 3D printing platform with AI print-failure detection based on a deep-learning model. ![Stars](https://img.shields.io/github/stars/TheSpaghettiDetective/obico-server?style=flat-square&label=%E2%AD%90)
- [Obico for Klipper](https://github.com/TheSpaghettiDetective/moonraker-obico) - Moonraker plugin that connects a Klipper-based 3D printer to Obico. ![Stars](https://img.shields.io/github/stars/TheSpaghettiDetective/moonraker-obico?style=flat-square&label=%E2%AD%90)
- [Obico for OctoPrint](https://github.com/TheSpaghettiDetective/OctoPrint-Obico) - OctoPrint plugin that connects a printer to an Obico Server, which can be self-hosted from the Obico Server repository. ![Stars](https://img.shields.io/github/stars/TheSpaghettiDetective/OctoPrint-Obico?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source Azure tools, including official SDKs and CLIs, Bicep and other infrastructure as code, Functions and Container Apps tooling, local emulators, AKS and cloud-native tools, Azure AI samples, cost and governance, and security posture tools.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Teams and Office add-in tooling, Entra and Exchange admin and security-assessment tools, and learning resources.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-3DPrinting&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-3DPrinting&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
