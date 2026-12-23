---
description: Companion Android app for Wonderful Kernel and rooted Android devices, with live telemetry, CPU/GPU/power tuning, KVM/iDroid mode, audited script modules and kernel flashing.
---

# Wonderful Kernel Manager

**Wonderful Kernel Manager** is our open-source Android companion app for
monitoring, tuning and flashing kernels. It pairs directly with Wonderful Kernel
on Pixel 9 and Exynos 9810 via our signed protocol, and also works on **Samsung
Galaxy A23 5G** and other **rooted non-Wonderful kernels** using standard
superuser access.

<div class="buttons">
<a class="button accent" href="https://github.com/wonderful-mobile/wonderful_manager/releases/download/v1.0.0-beta1/Wonderful_Kernel_Manager_v1.0.0-beta1.apk" target="_blank" rel="noopener">Download APK (v1.0.0-beta1)</a>
<a class="button" href="https://github.com/wonderful-mobile/wonderful_manager/releases" target="_blank" rel="noopener">All GitHub Releases</a>
<a class="button" href="@docs/wonderful-manager/">Manager docs</a>
<a class="button" href="https://github.com/wonderful-mobile/wonderful_manager" target="_blank" rel="noopener">Source code</a>
</div>

<div class="notice">
<strong>Upgrading from earlier alpha builds:</strong> <code>v1.0.0-beta1</code>
switches to the official Wonderful Mobile release signing key. If you installed
an earlier debug-signed <code>1.0.0-alpha.*</code> build, uninstall it once
before installing <code>v1.0.0-beta1</code>. Future releases will upgrade in
place.
</div>

<div class="screenshots">
<figure>
<img src="../assets/screenshots/overview-pixel.png" alt="Wonderful Kernel Manager on Google Pixel 9 Pro XL" loading="lazy">
<figcaption>Google Pixel 9 Pro XL (Tensor G4 · Full support)</figcaption>
</figure>
<figure>
<img src="../assets/screenshots/overview-exynos.png" alt="Wonderful Kernel Manager on Samsung Galaxy Note 9" loading="lazy">
<figcaption>Samsung Galaxy Note 9 (Exynos 9810 · Full support)</figcaption>
</figure>
</div>

## Device support

| Target | Mode | What works |
|---|---|---|
| **Google Pixel 9 series** (`zumapro`) | **Full Wonderful support** | ECDSA P-256 signed build badge, root-only `prctl` supercall, live ODPM power rails, read-only ASV/ECT FV tables, hardware bypass/wattage/voltage/stop charging, Mali-G715 DVFS &amp; VM/iDroid mode, boot-only pKVM &harr; nVHE toggle, thermal controls, CPU/ZRAM/I/O/TCP, script modules, per-app profiles and flasher. |
| **Samsung Exynos 9810** (Note 9 / S9 / S9+) | **Full Wonderful support** | ECDSA P-256 signed build badge, root-only `prctl` supercall, live CPU/GPU/MIF/INT undervolting &amp; FV tables, hardware charge bypass &amp; limits, Mali-G72 DVFS, Exynos TMU/IPA thermal modes, EL2 KVM tuning, script modules, per-app profiles and flasher. |
| **Samsung Galaxy A23 5G** (`a23xq`) | **Superuser / root only** | CPU cluster frequencies &amp; governors (`walt`/`schedutil`), Adreno 619 KGSL GPU (`devfreq`, throttling, adrenoboost, clocks), ZRAM/MGLRU/I/O/TCP, stock charging toggles, audited script modules, per-app profiles, CPU time-in-state, wakeup sources, log viewer and kernel flasher. Wonderful's own P-256 signing and `prctl` protocol are not enabled yet while KG Guard blocks on-device testing. |
| **Other rooted Android phones** | **Superuser / root only** | Standard sysfs tuning across Snapdragon (Adreno KGSL / WALT), Mali/Exynos/Tensor and generic `devfreq` devices. No Wonderful Kernel required. |

<div class="notice">
<strong>Why Galaxy A23 5G is root-only right now:</strong> Wonderful Kernel
Manager communicates with Pixel 9 and Exynos 9810 kernels through a signed
<code>build_info</code> block and root-only <code>prctl</code> interface. That
protocol has not been ported to <code>a23xq</code> yet because on-device testing
is paused while the maintainer's Galaxy A23 5G KG Guard is active. Everything
that works via standard root sysfs works on A23 5G today.
</div>

## Highlights

<div class="card-grid">
<div class="card">
<h3>Live telemetry &amp; diagnostics</h3>
<p>Real-time CPU cluster clocks, GPU load, battery/ODPM wattage, CPU Time-in-State &amp; deep sleep breakdown, wakeup sources and tabbed <code>dmesg</code> / <code>pstore</code> / <code>logcat</code> viewer.</p>
</div>
<div class="card">
<h3>CPU, GPU &amp; display tuning</h3>
<p>Per-cluster min/max clocks and governors (<code>schedutil</code>, <code>walt</code>, <code>sched_bore</code>), Mali &amp; Adreno KGSL GPU controls, refresh-rate locking and optional Exynos 9810 live voltage margins.</p>
</div>
<div class="card">
<h3>Power &amp; charging limits</h3>
<p>Hardware charge bypass, wattage/voltage/current caps and stop-at-% thresholds on Wonderful kernels, plus stock charging switches (<code>input_suspend</code>, <code>batt_slate_mode</code>) on generic rooted devices.</p>
</div>
<div class="card">
<h3>KVM &amp; iDroid virtualization</h3>
<p>One-tap VM &amp; emulation mode (raises <code>vm.max_map_count</code>, disables phantom process killer, tunes Mali DVFS &amp; <code>halt_poll_ns</code>) and Pixel 9 boot-only pKVM &harr; nVHE toggle.</p>
</div>
<div class="card">
<h3>Audited script modules &amp; profiles</h3>
<p>Sync optimization scripts or JSON profiles from GitHub/GitLab/raw URLs or local files with static security auditing, explicit source/risk warnings, SHA-256 verification on boot and screen-aware per-app profiles.</p>
</div>
<div class="card">
<h3>Built-in A/B flasher &amp; updater</h3>
<p>Flash AnyKernel3 zips to the active slot or <strong>inactive A/B slot (After OTA)</strong> without a PC/fastboot, back up either slot's boot partitions, verify ECDSA P-256 kernel signatures and check GitHub Releases with SHA-256 verification.</p>
</div>
</div>
