---
title: DITA 15kHz CRT Documentation Suite
nav: samples
---
[&larr; Back to Writing Samples](../samples.html){.btn-link}

## // Sample 02: Halcyon Workstation 15kHz CRT Deployment Guide (`a8-keeler.ditamap`)
<div class="sample-meta">DOCUMENT TYPE: STRUCTURED AUTHORING (DITA 1.3 XML) | DELIVERABLE: 1 ROOT MAP + 6 MODULAR TOPICS (CONCEPT / TASK / REFERENCE)</div>

This structured authoring sample demonstrates modular, topic-based technical documentation written in **DITA XML** for the **Halcyon** dual-GPU Linux workstation. It documents how to decouple desktop rendering (AMD Radeon RX 7900 XT) from native 15kHz analog CRT output (AMD Radeon R5 430 -> VGA2SCART -> Olympus OEV-203 broadcast monitor) under the Sway Wayland compositor.

<p style="margin: 12px 0;"><a href="../assets/samples/dita-crt-docs/a8-keeler-dita-package.zip" class="btn-link" download>&#128230; Download Complete DITA XML Package (.zip)</a> <a href="../assets/samples/dita-crt-docs/a8-keeler.ditamap" class="btn-link" target="_blank" style="margin-left: 6px;">&#128196; Raw a8-keeler.ditamap</a></p>

### 1. Root DITA Map & Topic Hierarchy (`a8-keeler.ditamap`)
Click any topic in the manifest table below to jump directly to its rendered output and raw DITA XML source on this page:

| Info Type | Topic Title | Source File | Quick Jump |
| :--- | :--- | :--- | :--- |
| **CONCEPT** | Hardware Architecture and Dual-GPU Topology | `concept-hardware-architecture.dita` | [Jump to Topic &darr;](#concept-hardware-architecture) |
| **CONCEPT** | Low Dot-Clock Native Video Modes | `concept-native-resolution-modes.dita` | [Jump to Topic &darr;](#concept-native-resolution-modes) |
| **TASK** | Embedding Custom EDID Firmware into the Initramfs | `task-embed-edid-initramfs.dita` | [Jump to Topic &darr;](#task-embed-edid-initramfs) |
| **TASK** | Launching Applications on the CRT Display | `task-launch-emulator-crt.dita` | [Jump to Topic &darr;](#task-launch-emulator-crt) |
| **REFERENCE** | Hardware and Display Timings Reference | `reference-hardware-specifications.dita` | [Jump to Topic &darr;](#ref-hardware-specifications) |
| **REFERENCE** | Launch Utilities and Keybindings Reference | `reference-shortcuts-and-commands.dita` | [Jump to Topic &darr;](#ref-shortcuts-and-commands) |

```xml
<?xml version="1.0" encoding="UTF-8"?>
<map id="map_halcyon_workstation">
    <title>Halcyon Workstation 15kHz CRT Deployment Guide</title>
    <topicref href="../topics/concept-hardware-architecture.dita" type="concept"/>
    <topicref href="../topics/concept-native-resolution-modes.dita" type="concept"/>
    <topicref href="../topics/task-embed-edid-initramfs.dita" type="task"/>
    <topicref href="../topics/task-launch-emulator-crt.dita" type="task"/>
    <topicref href="../topics/reference-hardware-specifications.dita" type="reference"/>
    <topicref href="../topics/reference-shortcuts-and-commands.dita" type="reference"/>
</map>
```

### 2. Modular DITA Topics (Rendered Output + Inspectable XML Source)
Each topic below is rendered directly from its DITA XML structure (`<conbody>`, `<taskbody>`, `<refbody>`), with a collapsible `<details>` drawer at the bottom of each card so you can inspect or download the raw `.dita` source file.

<div id="concept-hardware-architecture" class="sample-card" style="margin-bottom: 20px;">
<div class="sample-meta">DITA CONCEPT // ID: concept-hardware-architecture // AUTHOR: JESSICA KEELER // REVISED: 2026-11-07 // AUDIENCE: LINUX POWERUSER (EXPERT</div>
<h3 style="margin-top: 4px;">2.1 [CONCEPT] Hardware Architecture and Dual-GPU Topology</h3>
<p style="font-style:italic; color:var(--text-muted); margin-top:4px;">The Halcyon workstation distributes graphics processing across two discrete AMD GPUs to drive digital high-refresh monitors and an analog 15kHz CRT simultaneously.</p>
<p>The display pipeline decouples high-performance desktop graphics from analog video timing constraints by using a primary rendering GPU alongside a dedicated display sink GPU:</p>
<ul><li><strong>Primary Compute and Desktop GPU:</strong> An AMD Radeon RX 7900 XT drives two 1440p displays over DisplayPort at 165Hz and renders all 3D or accelerated application workloads.</li><li><strong>Secondary Analog Display Sink:</strong> An AMD Radeon R5 430 OEM card outputs analog RGBHV over a VGA port. The kernel parameter configuration forces this card onto the modern <code>amdgpu</code> driver stack.</li><li><strong>Sync Combiner:</strong> A Retro Upgrades VGA2SCART active adapter receives RGBHV from the R5 430. An integrated XOR logic gate combines separate horizontal and vertical synchronization pulses into composite sync (CSYNC).</li><li><strong>Target Display:</strong> An Olympus OEV-203 broadcast monitor (Sony Trinitron CRT) displays native 15kHz standard-definition video signals via RGB-EXT SYNC.</li></ul>
<p>Under the Sway Wayland compositor, frames rendered on the primary GPU are transferred via DMA-BUF over PCIe to the secondary display GPU without requiring a separate X11 server or nested compositor sessions.</p>
<details style="margin-top: 12px; border: 1px solid var(--border-light); background: var(--win-bg); padding: 6px 10px;"><summary style="cursor: pointer; font-family: var(--font-mono); font-size: 12px; font-weight: bold; color: var(--ctp-lavender);">&#9654; View Raw DITA XML Source (concept-hardware-architecture.dita) &mdash; <a href="../assets/samples/dita-crt-docs/concept-hardware-architecture.dita" download style="margin-left:6px;">[Download .dita]</a></summary>

```xml
<?xml version="1.0" encoding="UTF-8"?>
<concept id="concept-hardware-architecture">
    <title>Hardware Architecture and Dual-GPU Topology</title>
    <shortdesc>The Halcyon workstation distributes graphics processing across two discrete AMD GPUs to drive digital high-refresh monitors and an analog 15kHz CRT simultaneously.</shortdesc>
    <prolog>
        <author>Jessica Keeler</author>
        <critdates>
            <created date="2026-11-06"/>
            <revised modified="2026-11-07"/>
        </critdates>
        <metadata>
            <audience type="other" othertype="Linux Poweruser" job="other" otherjob="Retro Gaming" experiencelevel="expert"/>
            <category>Retro Gaming/Emulation</category>
        </metadata>
    </prolog>
    <conbody>
        <p>The display pipeline decouples high-performance desktop graphics from analog video timing constraints by using a primary rendering GPU alongside a dedicated display sink GPU:</p>
        <ul>
            <li><b>Primary Compute and Desktop GPU:</b> An AMD Radeon RX 7900 XT drives two 1440p displays over DisplayPort at 165Hz and renders all 3D or accelerated application workloads.</li>
            <li><b>Secondary Analog Display Sink:</b> An AMD Radeon R5 430 OEM card outputs analog RGBHV over a VGA port. The kernel parameter configuration forces this card onto the modern <codeph>amdgpu</codeph> driver stack.</li>
            <li><b>Sync Combiner:</b> A Retro Upgrades VGA2SCART active adapter receives RGBHV from the R5 430. An integrated XOR logic gate combines separate horizontal and vertical synchronization pulses into composite sync (CSYNC).</li>
            <li><b>Target Display:</b> An Olympus OEV-203 broadcast monitor (Sony Trinitron CRT) displays native 15kHz standard-definition video signals via RGB-EXT SYNC.</li>
        </ul>
        <p>Under the Sway Wayland compositor, frames rendered on the primary GPU are transferred via DMA-BUF over PCIe to the secondary display GPU without requiring a separate X11 server or nested compositor sessions.</p>
    </conbody>
</concept>
```

</details>
</div>

<div id="concept-native-resolution-modes" class="sample-card" style="margin-bottom: 20px;">
<div class="sample-meta">DITA CONCEPT // ID: concept-native-resolution-modes // AUTHOR: JESSICA KEELER // REVISED: 2026-11-07 // AUDIENCE: LINUX POWERUSER (EXPERT</div>
<h3 style="margin-top: 4px;">2.2 [CONCEPT] Low Dot-Clock Native Video Modes</h3>
<p style="font-style:italic; color:var(--text-muted); margin-top:4px;">Low dot-clock video modes allow emulators and retro PC ports to output directly to the CRT cathode ray grid without artificial horizontal scaling or bilinear blurring.</p>
<p>Standard modern graphics drivers restrict analog pixel clocks from dropping below 25 MHz, preventing native standard-definition display modes such as 320x240 progressive (6.25 MHz) or 640x480 interlaced (12.50 MHz). Systems often compensate by using super-resolutions (such as 2560x240) or scaling layers such as Gamescope.</p>
<p>Halcyon resolves this limitation by modifying the kernel and compositor:</p>
<ul><li><strong>Kernel PLL Patches:</strong> The <code>linux_kernel_15khz</code> patch set removes the lower phase-locked loop (PLL) clock limit in the AMD display engine, permitting pixel clocks down to 6.25 MHz.</li><li><strong>Interlaced Video Patching:</strong> The <code>gui-libs/wlroots</code> library is patched to permit interlaced video modes (<code>DRM_MODE_FLAG_INTERLACE</code>), allowing Sway to expose 640x480i for titles requiring high-resolution interlaced fields.</li></ul>
<div class="admonition admonition-caution"><strong>IMPORTANT:</strong> The active sync combiner strictly requires positive horizontal and vertical synchronization pulses (<code>+hsync +vsync</code>). Modelines containing negative synchronization trigger the adapter protection circuit and cut video output.</div>
<details style="margin-top: 12px; border: 1px solid var(--border-light); background: var(--win-bg); padding: 6px 10px;"><summary style="cursor: pointer; font-family: var(--font-mono); font-size: 12px; font-weight: bold; color: var(--ctp-lavender);">&#9654; View Raw DITA XML Source (concept-native-resolution-modes.dita) &mdash; <a href="../assets/samples/dita-crt-docs/concept-native-resolution-modes.dita" download style="margin-left:6px;">[Download .dita]</a></summary>

```xml
<?xml version="1.0" encoding="UTF-8"?>
<concept id="concept-native-resolution-modes">
    <title>Low Dot-Clock Native Video Modes</title>
    <shortdesc>Low dot-clock video modes allow emulators and retro PC ports to output directly to the CRT cathode ray grid without artificial horizontal scaling or bilinear blurring.</shortdesc>
    <prolog>
        <author>Jessica Keeler</author>
        <critdates>
            <created date="2026-11-06"/>
            <revised modified="2026-11-07"/>
        </critdates>
        <metadata>
            <audience type="other" othertype="Linux Poweruser" job="other" otherjob="Retro Gaming" experiencelevel="expert"/>
            <category>Retro Gaming/Emulation</category>
        </metadata>
    </prolog>
    <conbody>
        <p>Standard modern graphics drivers restrict analog pixel clocks from dropping below 25 MHz, preventing native standard-definition display modes such as 320x240 progressive (6.25 MHz) or 640x480 interlaced (12.50 MHz). Systems often compensate by using super-resolutions (such as 2560x240) or scaling layers such as Gamescope.</p>
        <p>Halcyon resolves this limitation by modifying the kernel and compositor:</p>
        <ul>
            <li><b>Kernel PLL Patches:</b> The <codeph>linux_kernel_15khz</codeph> patch set removes the lower phase-locked loop (PLL) clock limit in the AMD display engine, permitting pixel clocks down to 6.25 MHz.</li>
            <li><b>Interlaced Video Patching:</b> The <codeph>gui-libs/wlroots</codeph> library is patched to permit interlaced video modes (<codeph>DRM_MODE_FLAG_INTERLACE</codeph>), allowing Sway to expose 640x480i for titles requiring high-resolution interlaced fields.</li>
        </ul>
        <note type="important">The active sync combiner strictly requires positive horizontal and vertical synchronization pulses (<codeph>+hsync +vsync</codeph>). Modelines containing negative synchronization trigger the adapter protection circuit and cut video output.</note>
    </conbody>
</concept>
```

</details>
</div>

<div id="task-embed-edid-initramfs" class="sample-card" style="margin-bottom: 20px;">
<div class="sample-meta">DITA TASK // ID: task-embed-edid-initramfs // AUTHOR: JESSICA KEELER // REVISED: 2026-11-07 // AUDIENCE: LINUX POWERUSER (EXPERT</div>
<h3 style="margin-top: 4px;">2.3 [TASK] Embedding Custom EDID Firmware into the Initramfs</h3>
<p style="font-style:italic; color:var(--text-muted); margin-top:4px;">Generate the 128-byte 15kHz EDID binary and bundle it into the Dracut initramfs to ensure early kernel mode setting (KMS) synchronization.</p>
<div class="admonition admonition-tip"><strong>PREREQUISITES:</strong> Ensure you have administrative privileges (<code>sudo</code>), Python 3 installed, and Dracut configured on the host system.</div>
<p><strong>Context:</strong> Early kernel mode setting requires the EDID firmware to be accessible before the display server loads. Bundling the binary directly into the initramfs prevents out-of-range scan rates during system boot.</p>
<ol class="step-list"><li style="margin-bottom:10px;"><strong>Run the Python generator script to create the 128-byte EDID binary file:</strong><pre class="code-block" style="margin:6px 0;">python3 ~/dotfiles/firmware/generate_4mode_edid.py</pre><div style="font-size:12.5px; color:var(--text-muted); margin-top:4px;"><em>Step Result:</em> The script writes the compiled <code>15khz_dual.bin</code> file to <code>/lib/firmware/edid/</code>.</div></li><li style="margin-bottom:10px;"><strong>Verify that the binary file exists and measures exactly 128 bytes:</strong><pre class="code-block" style="margin:6px 0;">wc -c /lib/firmware/edid/15khz_dual.bin</pre><div style="font-size:12.5px; color:var(--text-muted); margin-top:4px;"><em>Step Result:</em> The terminal prints <code>128 /lib/firmware/edid/15khz_dual.bin</code>.</div></li><li style="margin-bottom:10px;"><strong>Rebuild the Dracut initramfs image including the firmware directory:</strong><pre class="code-block" style="margin:6px 0;">sudo dracut --kver $(uname -r) --force --include /lib/firmware/edid /lib/firmware/edid</pre><div style="font-size:12.5px; color:var(--text-muted); margin-top:4px;"><em>Step Result:</em> Dracut packs the kernel modules and firmware into the boot initramfs container.</div></li><li style="margin-bottom:10px;"><strong>Verify that the kernel command line parameters enforce early EDID attachment:</strong><pre class="code-block" style="margin:6px 0;">grep -o &quot;drm.edid_firmware=VGA-1:edid/15khz_dual.bin&quot; /proc/cmdline</pre><div style="font-size:12.5px; color:var(--text-muted); margin-top:4px;"><em>Step Result:</em> The matching configuration argument prints to stdout.</div></li></ol>
<details style="margin-top: 12px; border: 1px solid var(--border-light); background: var(--win-bg); padding: 6px 10px;"><summary style="cursor: pointer; font-family: var(--font-mono); font-size: 12px; font-weight: bold; color: var(--ctp-lavender);">&#9654; View Raw DITA XML Source (task-embed-edid-initramfs.dita) &mdash; <a href="../assets/samples/dita-crt-docs/task-embed-edid-initramfs.dita" download style="margin-left:6px;">[Download .dita]</a></summary>

```xml
<?xml version="1.0" encoding="UTF-8"?>
<task id="task-embed-edid-initramfs">
    <title>Embedding Custom EDID Firmware into the Initramfs</title>
    <shortdesc>Generate the 128-byte 15kHz EDID binary and bundle it into the Dracut initramfs to ensure early kernel mode setting (KMS) synchronization.</shortdesc>
    <prolog>
        <author>Jessica Keeler</author>
        <critdates>
            <created date="2026-11-06"/>
            <revised modified="2026-11-07"/>
        </critdates>
        <metadata>
            <audience type="other" othertype="Linux Poweruser" job="other" otherjob="Retro Gaming" experiencelevel="expert"/>
            <category>Retro Gaming/Emulation</category>
        </metadata>
    </prolog>
    <taskbody>
        <prereq>Ensure you have administrative privileges (<codeph>sudo</codeph>), Python 3 installed, and Dracut configured on the host system.</prereq>
        <context>Early kernel mode setting requires the EDID firmware to be accessible before the display server loads. Bundling the binary directly into the initramfs prevents out-of-range scan rates during system boot.</context>
        <steps>
            <step>
                <cmd>Run the Python generator script to create the 128-byte EDID binary file:</cmd>
                <info>
                    <codeblock>python3 ~/dotfiles/firmware/generate_4mode_edid.py</codeblock>
                </info>
                <stepresult>The script writes the compiled <filepath>15khz_dual.bin</filepath> file to <filepath>/lib/firmware/edid/</filepath>.</stepresult>
            </step>
            <step>
                <cmd>Verify that the binary file exists and measures exactly 128 bytes:</cmd>
                <info>
                    <codeblock>wc -c /lib/firmware/edid/15khz_dual.bin</codeblock>
                </info>
                <stepresult>The terminal prints <codeph>128 /lib/firmware/edid/15khz_dual.bin</codeph>.</stepresult>
            </step>
            <step>
                <cmd>Rebuild the Dracut initramfs image including the firmware directory:</cmd>
                <info>
                    <codeblock>sudo dracut --kver $(uname -r) --force --include /lib/firmware/edid /lib/firmware/edid</codeblock>
                </info>
                <stepresult>Dracut packs the kernel modules and firmware into the boot initramfs container.</stepresult>
            </step>
            <step>
                <cmd>Verify that the kernel command line parameters enforce early EDID attachment:</cmd>
                <info>
                    <codeblock>grep -o "drm.edid_firmware=VGA-1:edid/15khz_dual.bin" /proc/cmdline</codeblock>
                </info>
                <stepresult>The matching configuration argument prints to stdout.</stepresult>
            </step>
        </steps>
    </taskbody>
</task>
```

</details>
</div>

<div id="task-launch-emulator-crt" class="sample-card" style="margin-bottom: 20px;">
<div class="sample-meta">DITA TASK // ID: task-launch-emulator-crt // AUTHOR: JESSICA KEELER // REVISED: 2026-11-07 // AUDIENCE: LINUX POWERUSER (EXPERT</div>
<h3 style="margin-top: 4px;">2.4 [TASK] Launching Applications on the CRT Display</h3>
<p style="font-style:italic; color:var(--text-muted); margin-top:4px;">Execute emulators or native games on the 15kHz CRT display with dynamic resolution switching using the <code>crt-run</code> wrapper.</p>
<div class="admonition admonition-tip"><strong>PREREQUISITES:</strong> The Sway compositor must be active, with the CRT display connected and mapped to connector <code>VGA-1</code>.</div>
<p><strong>Context:</strong> The <code>crt-run</code> utility dynamically alters the video mode of the CRT before launching a target process, and automatically restores the default desktop mode when the process exits.</p>
<ol class="step-list"><li style="margin-bottom:10px;"><strong>Select the target video mode required by the application:</strong><div style="margin-top:4px;">Use <code>320x240</code> for progressive 240p titles (e.g., SNES, Genesis, Ship of Harkinian) or <code>640x480</code> for interlaced 480i titles (e.g., PS2, GameCube).</div></li><li style="margin-bottom:10px;"><strong>Execute the application through the <code>crt-run</code> wrapper:</strong><pre class="code-block" style="margin:6px 0;">crt-run 320x240 ~/.local/bin/launch-soh</pre><div style="font-size:12.5px; color:var(--text-muted); margin-top:4px;"><em>Step Result:</em> Sway switches <code>VGA-1</code> to 320x240, routes window focus to the CRT, and starts the game.</div></li><li style="margin-bottom:10px;"><strong>Verify controller input during background desktop multitasking:</strong><div style="margin-top:4px;">Click a window on the primary 1440p desktop and navigate using the gamepad.</div><div style="font-size:12.5px; color:var(--text-muted); margin-top:4px;"><em>Step Result:</em> The gamepad continues sending input events to the CRT application because <code>SDL_JOYSTICK_ALLOW_BACKGROUND_EVENTS=1</code> is active.</div></li><li style="margin-bottom:10px;"><strong>Exit the game application using the standard exit command or gamepad shortcut:</strong><div style="font-size:12.5px; color:var(--text-muted); margin-top:4px;"><em>Step Result:</em> The bash execution trap triggers, automatically restoring <code>VGA-1</code> to its default resolution.</div></li></ol>
<details style="margin-top: 12px; border: 1px solid var(--border-light); background: var(--win-bg); padding: 6px 10px;"><summary style="cursor: pointer; font-family: var(--font-mono); font-size: 12px; font-weight: bold; color: var(--ctp-lavender);">&#9654; View Raw DITA XML Source (task-launch-emulator-crt.dita) &mdash; <a href="../assets/samples/dita-crt-docs/task-launch-emulator-crt.dita" download style="margin-left:6px;">[Download .dita]</a></summary>

```xml
<?xml version="1.0" encoding="UTF-8"?>
<task id="task-launch-emulator-crt">
    <title>Launching Applications on the CRT Display</title>
    <shortdesc>Execute emulators or native games on the 15kHz CRT display with dynamic resolution switching using the <codeph>crt-run</codeph> wrapper.</shortdesc>
    <prolog>
        <author>Jessica Keeler</author>
        <critdates>
            <created date="2026-11-06"/>
            <revised modified="2026-11-07"/>
        </critdates>
        <metadata>
            <audience type="other" othertype="Linux Poweruser" job="other" otherjob="Retro Gaming" experiencelevel="expert"/>
            <category>Retro Gaming/Emulation</category>
        </metadata>
    </prolog>
    <taskbody>
        <prereq>The Sway compositor must be active, with the CRT display connected and mapped to connector <codeph>VGA-1</codeph>.</prereq>
        <context>The <codeph>crt-run</codeph> utility dynamically alters the video mode of the CRT before launching a target process, and automatically restores the default desktop mode when the process exits.</context>
        <steps>
            <step>
                <cmd>Select the target video mode required by the application:</cmd>
                <info>Use <codeph>320x240</codeph> for progressive 240p titles (e.g., SNES, Genesis, Ship of Harkinian) or <codeph>640x480</codeph> for interlaced 480i titles (e.g., PS2, GameCube).</info>
            </step>
            <step>
                <cmd>Execute the application through the <codeph>crt-run</codeph> wrapper:</cmd>
                <info>
                    <codeblock>crt-run 320x240 ~/.local/bin/launch-soh</codeblock>
                </info>
                <stepresult>Sway switches <codeph>VGA-1</codeph> to 320x240, routes window focus to the CRT, and starts the game.</stepresult>
            </step>
            <step>
                <cmd>Verify controller input during background desktop multitasking:</cmd>
                <info>Click a window on the primary 1440p desktop and navigate using the gamepad.</info>
                <stepresult>The gamepad continues sending input events to the CRT application because <codeph>SDL_JOYSTICK_ALLOW_BACKGROUND_EVENTS=1</codeph> is active.</stepresult>
            </step>
            <step>
                <cmd>Exit the game application using the standard exit command or gamepad shortcut:</cmd>
                <stepresult>The bash execution trap triggers, automatically restoring <codeph>VGA-1</codeph> to its default resolution.</stepresult>
            </step>
        </steps>
    </taskbody>
</task>
```

</details>
</div>

<div id="ref-hardware-specifications" class="sample-card" style="margin-bottom: 20px;">
<div class="sample-meta">DITA REFERENCE // ID: ref-hardware-specifications // AUTHOR: JESSICA KEELER // REVISED: 2026-11-07 // AUDIENCE: LINUX POWERUSER (EXPERT</div>
<h3 style="margin-top: 4px;">2.5 [REFERENCE] Hardware and Display Timings Reference</h3>
<p style="font-style:italic; color:var(--text-muted); margin-top:4px;">Hardware components, video connector assignments, and detailed EDID timing specifications for the Halcyon workstation.</p>
<h4 style="font-family:var(--font-mono); color:var(--ctp-mauve); margin:14px 0 6px 0;">Video Output and GPU Assignments</h4>
<table class="bevel-out" style="width:100%; border-collapse:collapse; margin:12px 0; font-size:13px;"><thead><tr><th style="border:1px solid var(--border-dark); padding:6px 8px; background:var(--ctp-surface0); text-align:left; font-family:var(--font-mono);">Device Name</th><th style="border:1px solid var(--border-dark); padding:6px 8px; background:var(--ctp-surface0); text-align:left; font-family:var(--font-mono);">PCI Address</th><th style="border:1px solid var(--border-dark); padding:6px 8px; background:var(--ctp-surface0); text-align:left; font-family:var(--font-mono);">Output Port</th><th style="border:1px solid var(--border-dark); padding:6px 8px; background:var(--ctp-surface0); text-align:left; font-family:var(--font-mono);">Assigned Display</th></tr></thead><tbody><tr><td style="border:1px solid var(--border-dark); padding:6px 8px;">AMD Radeon RX 7900 XT</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">0000:03:00.0</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">DP-1</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">Primary 1440p Display (pos: 0 0)</td></tr><tr><td style="border:1px solid var(--border-dark); padding:6px 8px;">AMD Radeon RX 7900 XT</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">0000:03:00.0</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">DP-2</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">Secondary 1440p Display (pos: 2560 0)</td></tr><tr><td style="border:1px solid var(--border-dark); padding:6px 8px;">AMD Radeon R5 430 OEM</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">0000:04:00.0</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">VGA-1</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">Olympus OEV-203 CRT (pos: 0 1440)</td></tr></tbody></table>
<h4 style="font-family:var(--font-mono); color:var(--ctp-mauve); margin:14px 0 6px 0;">EDID Detailed Timing Descriptor (DTD) Slots</h4>
<table class="bevel-out" style="width:100%; border-collapse:collapse; margin:12px 0; font-size:13px;"><thead><tr><th style="border:1px solid var(--border-dark); padding:6px 8px; background:var(--ctp-surface0); text-align:left; font-family:var(--font-mono);">Slot</th><th style="border:1px solid var(--border-dark); padding:6px 8px; background:var(--ctp-surface0); text-align:left; font-family:var(--font-mono);">Resolution</th><th style="border:1px solid var(--border-dark); padding:6px 8px; background:var(--ctp-surface0); text-align:left; font-family:var(--font-mono);">Refresh Rate</th><th style="border:1px solid var(--border-dark); padding:6px 8px; background:var(--ctp-surface0); text-align:left; font-family:var(--font-mono);">Pixel Clock</th><th style="border:1px solid var(--border-dark); padding:6px 8px; background:var(--ctp-surface0); text-align:left; font-family:var(--font-mono);">Synchronization Polarity</th></tr></thead><tbody><tr><td style="border:1px solid var(--border-dark); padding:6px 8px;">1 (Preferred)</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">640x480i</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">60 Hz</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">12.50 MHz</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">+hsync +vsync (Interlaced)</td></tr><tr><td style="border:1px solid var(--border-dark); padding:6px 8px;">2</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">320x240p</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">60 Hz</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">6.25 MHz</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">+hsync +vsync (Progressive)</td></tr><tr><td style="border:1px solid var(--border-dark); padding:6px 8px;">3</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">2560x240p</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">60 Hz</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">50.00 MHz</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">+hsync +vsync (Super-Res Progressive)</td></tr><tr><td style="border:1px solid var(--border-dark); padding:6px 8px;">4</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">2560x480i</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">60 Hz</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">50.00 MHz</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">+hsync +vsync (Super-Res Interlaced)</td></tr></tbody></table>
<details style="margin-top: 12px; border: 1px solid var(--border-light); background: var(--win-bg); padding: 6px 10px;"><summary style="cursor: pointer; font-family: var(--font-mono); font-size: 12px; font-weight: bold; color: var(--ctp-lavender);">&#9654; View Raw DITA XML Source (reference-hardware-specifications.dita) &mdash; <a href="../assets/samples/dita-crt-docs/reference-hardware-specifications.dita" download style="margin-left:6px;">[Download .dita]</a></summary>

```xml
<?xml version="1.0" encoding="UTF-8"?>
<reference id="ref-hardware-specifications">
    <title>Hardware and Display Timings Reference</title>
    <shortdesc>Hardware components, video connector assignments, and detailed EDID timing specifications for the Halcyon workstation.</shortdesc>
    <prolog>
        <author>Jessica Keeler</author>
        <critdates>
            <created date="2026-11-06"/>
            <revised modified="2026-11-07"/>
        </critdates>
        <metadata>
            <audience type="other" othertype="Linux Poweruser" job="other" otherjob="Retro Gaming" experiencelevel="expert"/>
            <category>Retro Gaming/Emulation</category>
        </metadata>
    </prolog>
    <refbody>
        <section id="video-output-gpu-assignments">
            <title>Video Output and GPU Assignments</title>
            <table>
                <tgroup cols="4">
                    <colspec colname="c1" colwidth="1.5*"/>
                    <colspec colname="c2" colwidth="1*"/>
                    <colspec colname="c3" colwidth="1.5*"/>
                    <colspec colname="c4" colwidth="2*"/>
                    <thead>
                        <row>
                            <entry>Device Name</entry>
                            <entry>PCI Address</entry>
                            <entry>Output Port</entry>
                            <entry>Assigned Display</entry>
                        </row>
                    </thead>
                    <tbody>
                        <row>
                            <entry>AMD Radeon RX 7900 XT</entry>
                            <entry>0000:03:00.0</entry>
                            <entry>DP-1</entry>
                            <entry>Primary 1440p Display (pos: 0 0)</entry>
                        </row>
                        <row>
                            <entry>AMD Radeon RX 7900 XT</entry>
                            <entry>0000:03:00.0</entry>
                            <entry>DP-2</entry>
                            <entry>Secondary 1440p Display (pos: 2560 0)</entry>
                        </row>
                        <row>
                            <entry>AMD Radeon R5 430 OEM</entry>
                            <entry>0000:04:00.0</entry>
                            <entry>VGA-1</entry>
                            <entry>Olympus OEV-203 CRT (pos: 0 1440)</entry>
                        </row>
                    </tbody>
                </tgroup>
            </table>
        </section>
        <section id="edid-detailed-timing-descriptor-slots">
            <title>EDID Detailed Timing Descriptor (DTD) Slots</title>
            <table>
                <tgroup cols="5">
                    <colspec colname="c1" colwidth="1*"/>
                    <colspec colname="c2" colwidth="1.5*"/>
                    <colspec colname="c3" colwidth="1.2*"/>
                    <colspec colname="c4" colwidth="1.5*"/>
                    <colspec colname="c5" colwidth="2*"/>
                    <thead>
                        <row>
                            <entry>Slot</entry>
                            <entry>Resolution</entry>
                            <entry>Refresh Rate</entry>
                            <entry>Pixel Clock</entry>
                            <entry>Synchronization Polarity</entry>
                        </row>
                    </thead>
                    <tbody>
                        <row>
                            <entry>1 (Preferred)</entry>
                            <entry>640x480i</entry>
                            <entry>60 Hz</entry>
                            <entry>12.50 MHz</entry>
                            <entry>+hsync +vsync (Interlaced)</entry>
                        </row>
                        <row>
                            <entry>2</entry>
                            <entry>320x240p</entry>
                            <entry>60 Hz</entry>
                            <entry>6.25 MHz</entry>
                            <entry>+hsync +vsync (Progressive)</entry>
                        </row>
                        <row>
                            <entry>3</entry>
                            <entry>2560x240p</entry>
                            <entry>60 Hz</entry>
                            <entry>50.00 MHz</entry>
                            <entry>+hsync +vsync (Super-Res Progressive)</entry>
                        </row>
                        <row>
                            <entry>4</entry>
                            <entry>2560x480i</entry>
                            <entry>60 Hz</entry>
                            <entry>50.00 MHz</entry>
                            <entry>+hsync +vsync (Super-Res Interlaced)</entry>
                        </row>
                    </tbody>
                </tgroup>
            </table>
        </section>
    </refbody>
</reference>
```

</details>
</div>

<div id="ref-shortcuts-and-commands" class="sample-card" style="margin-bottom: 20px;">
<div class="sample-meta">DITA REFERENCE // ID: ref-shortcuts-and-commands // AUTHOR: JESSICA KEELER // REVISED: 2026-11-07 // AUDIENCE: LINUX POWERUSER (EXPERT</div>
<h3 style="margin-top: 4px;">2.6 [REFERENCE] Launch Utilities and Keybindings Reference</h3>
<p style="font-style:italic; color:var(--text-muted); margin-top:4px;">Command-line launch wrappers and Sway compositor keyboard bindings configured for CRT operation.</p>
<h4 style="font-family:var(--font-mono); color:var(--ctp-mauve); margin:14px 0 6px 0;">Sway CRT Compositor Shortcuts</h4>
<table class="bevel-out" style="width:100%; border-collapse:collapse; margin:12px 0; font-size:13px;"><thead><tr><th style="border:1px solid var(--border-dark); padding:6px 8px; background:var(--ctp-surface0); text-align:left; font-family:var(--font-mono);">Keybinding</th><th style="border:1px solid var(--border-dark); padding:6px 8px; background:var(--ctp-surface0); text-align:left; font-family:var(--font-mono);">Operational Function</th></tr></thead><tbody><tr><td style="border:1px solid var(--border-dark); padding:6px 8px;"><code>$mod + 0</code></td><td style="border:1px solid var(--border-dark); padding:6px 8px;">Move focus to CRT workspace (Workspace 10).</td></tr><tr><td style="border:1px solid var(--border-dark); padding:6px 8px;"><code>$mod + Shift + 0</code></td><td style="border:1px solid var(--border-dark); padding:6px 8px;">Move the currently focused application window to the CRT display.</td></tr><tr><td style="border:1px solid var(--border-dark); padding:6px 8px;"><code>$mod + Shift + F1</code></td><td style="border:1px solid var(--border-dark); padding:6px 8px;">Force <code>VGA-1</code> into native 320x240p progressive scanline mode.</td></tr><tr><td style="border:1px solid var(--border-dark); padding:6px 8px;"><code>$mod + Shift + F2</code></td><td style="border:1px solid var(--border-dark); padding:6px 8px;">Force <code>VGA-1</code> into native 640x480i interlaced high-resolution mode.</td></tr><tr><td style="border:1px solid var(--border-dark); padding:6px 8px;"><code>$mod + Shift + g</code></td><td style="border:1px solid var(--border-dark); padding:6px 8px;">Launch EmulationStation Desktop Edition (ES-DE) on Workspace 10.</td></tr></tbody></table>
<h4 style="font-family:var(--font-mono); color:var(--ctp-mauve); margin:14px 0 6px 0;">Executable Launch Wrappers</h4>
<table class="bevel-out" style="width:100%; border-collapse:collapse; margin:12px 0; font-size:13px;"><thead><tr><th style="border:1px solid var(--border-dark); padding:6px 8px; background:var(--ctp-surface0); text-align:left; font-family:var(--font-mono);">Script</th><th style="border:1px solid var(--border-dark); padding:6px 8px; background:var(--ctp-surface0); text-align:left; font-family:var(--font-mono);">Target Resolution</th><th style="border:1px solid var(--border-dark); padding:6px 8px; background:var(--ctp-surface0); text-align:left; font-family:var(--font-mono);">Description</th></tr></thead><tbody><tr><td style="border:1px solid var(--border-dark); padding:6px 8px;"><code>crt-run</code></td><td style="border:1px solid var(--border-dark); padding:6px 8px;">User-defined</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">Dynamic pre- and post-resolution wrapper for arbitrary commands.</td></tr><tr><td style="border:1px solid var(--border-dark); padding:6px 8px;"><code>launch-es-de</code></td><td style="border:1px solid var(--border-dark); padding:6px 8px;">320x240p</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">Boots the ES-DE frontend on VGA-1 with background input polling enabled.</td></tr><tr><td style="border:1px solid var(--border-dark); padding:6px 8px;"><code>launch-soh</code></td><td style="border:1px solid var(--border-dark); padding:6px 8px;">320x240p</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">Boots the native Ship of Harkinian executable directly into 240p.</td></tr><tr><td style="border:1px solid var(--border-dark); padding:6px 8px;"><code>launch-ps2</code></td><td style="border:1px solid var(--border-dark); padding:6px 8px;">640x480i</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">Launches PCSX2 in native interlaced mode for PlayStation 2 titles.</td></tr><tr><td style="border:1px solid var(--border-dark); padding:6px 8px;"><code>launch-project-plus</code></td><td style="border:1px solid var(--border-dark); padding:6px 8px;">640x480i</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">Launches Dolphin running Project+ in 480i mode.</td></tr><tr><td style="border:1px solid var(--border-dark); padding:6px 8px;"><code>launch-steam-bpm</code></td><td style="border:1px solid var(--border-dark); padding:6px 8px;">640x480i</td><td style="border:1px solid var(--border-dark); padding:6px 8px;">Runs Steam Big Picture within a 4:3 Gamescope container.</td></tr></tbody></table>
<details style="margin-top: 12px; border: 1px solid var(--border-light); background: var(--win-bg); padding: 6px 10px;"><summary style="cursor: pointer; font-family: var(--font-mono); font-size: 12px; font-weight: bold; color: var(--ctp-lavender);">&#9654; View Raw DITA XML Source (reference-shortcuts-and-commands.dita) &mdash; <a href="../assets/samples/dita-crt-docs/reference-shortcuts-and-commands.dita" download style="margin-left:6px;">[Download .dita]</a></summary>

```xml
<?xml version="1.0" encoding="UTF-8"?>
<reference id="ref-shortcuts-and-commands">
    <title>Launch Utilities and Keybindings Reference</title>
    <shortdesc>Command-line launch wrappers and Sway compositor keyboard bindings configured for CRT operation.</shortdesc>
    <prolog>
        <author>Jessica Keeler</author>
        <critdates>
            <created date="2026-11-06"/>
            <revised modified="2026-11-07"/>
        </critdates>
        <metadata>
            <audience type="other" othertype="Linux Poweruser" job="other" otherjob="Retro Gaming" experiencelevel="expert"/>
            <category>Retro Gaming/Emulation</category>
        </metadata>
    </prolog>
    <refbody>
        <section id="sway-crt-compositor-shortcuts">
            <title>Sway CRT Compositor Shortcuts</title>
            <table>
                <tgroup cols="2">
                    <colspec colname="c1" colwidth="1.5*"/>
                    <colspec colname="c2" colwidth="3*"/>
                    <thead>
                        <row>
                            <entry>Keybinding</entry>
                            <entry>Operational Function</entry>
                        </row>
                    </thead>
                    <tbody>
                        <row>
                            <entry><codeph>$mod + 0</codeph></entry>
                            <entry>Move focus to CRT workspace (Workspace 10).</entry>
                        </row>
                        <row>
                            <entry><codeph>$mod + Shift + 0</codeph></entry>
                            <entry>Move the currently focused application window to the CRT display.</entry>
                        </row>
                        <row>
                            <entry><codeph>$mod + Shift + F1</codeph></entry>
                            <entry>Force <codeph>VGA-1</codeph> into native 320x240p progressive scanline mode.</entry>
                        </row>
                        <row>
                            <entry><codeph>$mod + Shift + F2</codeph></entry>
                            <entry>Force <codeph>VGA-1</codeph> into native 640x480i interlaced high-resolution mode.</entry>
                        </row>
                        <row>
                            <entry><codeph>$mod + Shift + g</codeph></entry>
                            <entry>Launch EmulationStation Desktop Edition (ES-DE) on Workspace 10.</entry>
                        </row>
                    </tbody>
                </tgroup>
            </table>
        </section>
        <section id="executable-launch-wrappers">
            <title>Executable Launch Wrappers</title>
            <table>
                <tgroup cols="3">
                    <colspec colname="c1" colwidth="1.5*"/>
                    <colspec colname="c2" colwidth="1*"/>
                    <colspec colname="c3" colwidth="3*"/>
                    <thead>
                        <row>
                            <entry>Script</entry>
                            <entry>Target Resolution</entry>
                            <entry>Description</entry>
                        </row>
                    </thead>
                    <tbody>
                        <row>
                            <entry><cmdname>crt-run</cmdname></entry>
                            <entry>User-defined</entry>
                            <entry>Dynamic pre- and post-resolution wrapper for arbitrary commands.</entry>
                        </row>
                        <row>
                            <entry><cmdname>launch-es-de</cmdname></entry>
                            <entry>320x240p</entry>
                            <entry>Boots the ES-DE frontend on VGA-1 with background input polling enabled.</entry>
                        </row>
                        <row>
                            <entry><cmdname>launch-soh</cmdname></entry>
                            <entry>320x240p</entry>
                            <entry>Boots the native Ship of Harkinian executable directly into 240p.</entry>
                        </row>
                        <row>
                            <entry><cmdname>launch-ps2</cmdname></entry>
                            <entry>640x480i</entry>
                            <entry>Launches PCSX2 in native interlaced mode for PlayStation 2 titles.</entry>
                        </row>
                        <row>
                            <entry><cmdname>launch-project-plus</cmdname></entry>
                            <entry>640x480i</entry>
                            <entry>Launches Dolphin running Project+ in 480i mode.</entry>
                        </row>
                        <row>
                            <entry><cmdname>launch-steam-bpm</cmdname></entry>
                            <entry>640x480i</entry>
                            <entry>Runs Steam Big Picture within a 4:3 Gamescope container.</entry>
                        </row>
                    </tbody>
                </tgroup>
            </table>
        </section>
    </refbody>
</reference>
```

</details>
</div>
