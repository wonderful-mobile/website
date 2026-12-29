---
description: Wonderful Kernel is a custom Android kernel tuned per device for Google Pixel 9 series, Samsung Exynos 9810 and Galaxy A23 5G.
---

# Wonderful Kernel

Wonderful Kernel starts from each phone's real kernel source, keeps hardware
drivers and stock firmware compatibility intact, and applies targeted,
documented optimizations for each SoC.

<div class="buttons">
<a class="button accent" href="../download/">Download</a>
<a class="button" href="../wonderful-manager/">Wonderful Kernel Manager</a>
<a class="button" href="@docs/wonderful-kernel/install/">Install guide</a>
<a class="button" href="@docs/wonderful-kernel/upgrade/">Upgrade guide</a>
</div>

## Supported phones

Each device card below lists both the **kernel optimizations** tuned for that
hardware and its **Wonderful Kernel Manager** support level.

<div class="card-grid">
<a class="card device-card" href="@docs/wonderful-kernel/google-zumapro/">
<img src="../assets/devices/zumapro.webp" alt="Google Pixel 9 series" width="72" height="72" loading="lazy">
<span>
<h3>Google Pixel 9 series</h3>
<p>Pixel 9, 9 Pro, 9 Pro XL, 9 Pro Fold, 9a · Tensor G4 · Linux 6.1.177 (GKI) · Stock Pixel ROM</p>
<span class="tags">
<span class="tag">zumapro</span>
<span class="tag beta">Beta (v1.0.0-beta1)</span>
<span class="tag beta">Manager: Full support</span>
</span>
</span>
</a>
<a class="card device-card" href="@docs/wonderful-kernel/samsung-exynos9810/">
<img src="../assets/devices/exynos9810.webp" alt="Samsung Galaxy Note 9 and S9 series" width="72" height="72" loading="lazy">
<span>
<h3>Samsung Galaxy Note 9 / S9 / S9+</h3>
<p>SM-N960F/N, SM-G960F/N, SM-G965F/N · Exynos 9810 · Linux 4.9.337 · One UI ports</p>
<span class="tags">
<span class="tag">exynos9810</span>
<span class="tag beta">Beta (v1.0.0-beta1)</span>
<span class="tag beta">Manager: Full support</span>
</span>
</span>
</a>
<a class="card device-card" href="@guides/wonderful-kernel/samsung-a23xq/">
<img src="https://dl.techtransthai.org/wonderful-mobile/devices/a23xq.webp" alt="Samsung Galaxy A23 5G" width="72" height="72" loading="lazy">
<span>
<h3>Samsung Galaxy A23 5G</h3>
<p>SM-A236B, SM-A236E · Snapdragon 695 · Public Linux 5.4.254</p>
<span class="tags">
<span class="tag">a23xq</span>
<span class="tag beta">Beta (v0.9.0)</span>
<span class="tag beta">Manager: Full support</span>
</span>
</span>
</a>
</div>

## Device-specific optimizations

Because Tensor G4, Exynos 9810 and Snapdragon 695 have completely different
firmware, hypervisors and thermal designs, Wonderful Kernel tunes each platform
separately rather than shipping generic tweaks.

<div class="card-grid">
<div class="card">
<h3>Google Pixel 9 series (zumapro)</h3>
<p>Built on Android 17 (CP4A) Linux 6.1.177 with upstream Tensor G4 GKI improvements.</p>
<ul class="feature-list">
<li><strong>KVM &amp; iDroid virtualization:</strong> vhost (net, vsock, scsi), THP, io_uring, seccomp cache, raised <code>vm.max_map_count</code>, fast Mali-G715 DVFS ramp and boot-only pKVM &harr; nVHE switching without breaking <code>dm-verity</code> or <code>vendor_boot</code>.</li>
<li><strong>Charging &amp; power telemetry:</strong> Hardware charge bypass, wattage/voltage/stop limits via Google Battery PPS and live ODPM power rail readings.</li>
<li><strong>Thermal &amp; ASV visibility:</strong> Read-only factory ASV/ECT frequency-voltage table reader (voltage writes remain hardware-locked by Tensor ACPM firmware) and optional thermal throttling controls.</li>
<li><strong>Signed Wonderful protocol:</strong> Root-only <code>prctl</code> supercall and ECDSA P-256 signed build verification with KernelSU-Next, SUSFS and NoMount v23.</li>
</ul>
</div>

<div class="card">
<h3>Samsung Exynos 9810 (Note 9 / S9 / S9+)</h3>
<p>Built on Linux 4.9.337 and optimized for One UI port ROMs with EL2 virtualization enabled.</p>
<ul class="feature-list">
<li><strong>EL2 KVM &amp; QEMU:</strong> Full ARM64 EL2 KVM with vhost-net/vsock, THP, BPF JIT, ARMv8.2 LSE atomics and tunable <code>halt_poll_ns</code>.</li>
<li><strong>Live undervolting &amp; FV tables:</strong> Optional per-domain voltage margins and live frequency-voltage table control for CPU, GPU, MIF and INT.</li>
<li><strong>GPU, thermal &amp; charging:</strong> Mali-G72 DVFS controls, selectable Exynos TMU/IPA thermal modes, hardware charge bypass and current limits.</li>
<li><strong>Knox removed &amp; signed protocol:</strong> Samsung Knox hypervisor, DEFEX, PROCA and FIVE switched off; root-only <code>prctl</code> supercall, ECDSA P-256 signed build metadata, KernelSU-Next, SUSFS and NoMount.</li>
</ul>
</div>

<div class="card">
<h3>Samsung Galaxy A23 5G (a23xq)</h3>
<p>The public 0.9.0 ZIPs require the original compatible Linux 5.4 vendor. The 0.9.5 Beta (5.4) and Experimental (6.1) builds use different paired drivers and are in private testing. <a href="@guides/wonderful-kernel/samsung-a23xq/#compatibility">Check your vendor and recovery options</a>.</p>
<ul class="feature-list">
<li><strong>Compiler &amp; CPU tuning:</strong> Compiled with Android Clang 12 at <code>-O3</code> with ThinLTO, tuned for Cortex-A55/A78 while keeping Samsung's WALT scheduler and boost settings.</li>
<li><strong>Memory, networking &amp; NoMount:</strong> Multi-Gen LRU (MGLRU) enabled by default, TCP BBRv3 + <code>fq_codel</code>, ZRAM LZ4/ZSTD with writeback, NoMount v2.3.1 and extra I/O schedulers (Kyber, BFQ, mq-deadline).</li>
<li><strong>Samsung Knox removed &amp; signed protocol:</strong> Knox hypervisor (uh, RKP, KDP), DEFEX, PROCA, FIVE and Knox network monitoring switched off; root-only <code>prctl</code> supercall and ECDSA P-256 signed metadata.</li>
<li><strong>Flexible root variants:</strong> Beta builds for Vanilla (APatch-ready), KernelSU-Next and KernelSU-Next-SUSFS, plus Experimental SukiSU and BakaSU variants.</li>
</ul>
</div>
</div>

The full breakdown is on the <a href="@docs/wonderful-kernel/tweaks/">Tweaks</a>
page.

## Wonderful Kernel Manager support

| Device | Support level | What works | Notes |
|---|---|---|---|
| **Google Pixel 9 series** (`zumapro`) | **Full support** | Signed build verification, root-only `prctl` supercall, ODPM power rails, ASV/ECT FV reader, hardware bypass/PPS charging, Mali-G715 DVFS &amp; VM/iDroid mode, pKVM &harr; nVHE toggle, CPU/ZRAM/I/O/TCP, script modules, per-app profiles, kernel flasher | Production Tensor G4 ACPM firmware hardware-locks voltage writes, so FV tables are read-only. |
| **Samsung Exynos 9810** (`crownlte` / `star2lte` / `starlte`) | **Full support** | Signed build verification, root-only `prctl` supercall, live CPU/GPU/MIF/INT undervolting &amp; FV tables, hardware charge bypass &amp; limits, Mali-G72 &amp; Exynos TMU/IPA modes, EL2 KVM controls, script modules, per-app profiles | Live voltage margins are supported on Exynos 9810. |
| **Samsung Galaxy A23 5G** (`a23xq`) | **Full support** | Signed build verification (`v0.9.0+`), root-only `prctl` supercall, CPU frequencies/governors (`walt`/`schedutil`), Adreno 619 KGSL GPU &amp; throttling/adrenoboost, ZRAM/MGLRU/I/O/BBRv3, stock charging controls, audited script modules, per-app profiles, CPU time-in-state, logs &amp; flasher | Full signed Wonderful protocol + Adreno KGSL controls. |

See the [Wonderful Kernel Manager](wonderful-manager.md) page for downloads and
screenshots.

<div class="notice">
<strong>ROM compatibility notices:</strong>
<ul>
<li><strong>Google Pixel 9 series (<code>zumapro</code>):</strong> Optimized for <strong>stock Google Pixel ROM</strong>. Custom AOSP ROMs may work, but are not guaranteed.</li>
<li><strong>Samsung Exynos 9810 (Note 9 / S9 / S9+):</strong> Optimized for <strong>One UI port ROMs</strong>. <strong>Stock One UI and AOSP ROMs may not work or may bootloop.</strong> You have been warned.</li>
<li><strong>Samsung Galaxy A23 5G (<code>a23xq</code>):</strong> Made for <strong>stock One UI, GSIs and One UI ports only</strong>. Device-specific AOSP ROMs such as LineageOS will not boot.</li>
</ul>
</div>

Want Wonderful Kernel on another phone?
[Fill in the device request form](https://forms.gle/Nhc1xfisRKfXGBL47).

## Root variants

Depending on the device, releases include built-in root managers with optional
SUSFS or NoMount:

<div class="card-grid">
<div class="card logo-row">
<img src="../assets/logos/kernelsu-next.webp" alt="KernelSU-Next logo" width="48" height="48">
<span><h3>KernelSU-Next</h3><p>Default across Pixel 9, Exynos 9810 and Galaxy A23 5G. Extra module features and active support.</p></span>
</div>
<div class="card logo-row">
<img src="../assets/logos/sukisu.svg" alt="SukiSU logo" width="48" height="48">
<span><h3>SukiSU</h3><p>KernelSU fork with SUSFS built in (SukiSU-Nova v3.0.0). Offered as an <strong>experimental</strong> variant on Exynos 9810 and Galaxy A23 5G.</p></span>
</div>
<div class="card logo-row">
<img src="../assets/logos/bakasu.svg" alt="BakaSU logo" width="48" height="48">
<span><h3>BakaSU</h3><p>KernelSU fork with SUSFS built in and minimal kernel hooks (BakaSU v1.0.0). Offered as an <strong>experimental</strong> variant on Exynos 9810 and Galaxy A23 5G.</p></span>
</div>
<div class="card logo-row">
<img src="../assets/logos/susfs.webp" alt="SUSFS logo" width="48" height="48">
<span><h3>+ SUSFS</h3><p>Hides root and mounts from apps that block rooted phones. Optional on A23 5G, bundled with NoMount on Pixel 9 and Exynos 9810 root builds.</p></span>
</div>
</div>

There is also a **Vanilla** variant without root on all three devices. Comparison
and matching manager versions:
<a href="@docs/wonderful-kernel/root-managers/">Root managers</a>.
