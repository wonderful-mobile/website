---
description: Companion Android app for Wonderful Kernel and rooted Android devices, with live telemetry, CPU/GPU/power tuning, KVM/iDroid mode, audited script modules and kernel flashing.
---

# Wonderful Kernel Manager

**Wonderful Kernel Manager** is our open-source Android companion app for
monitoring, tuning and flashing kernels. It pairs directly with Wonderful Kernel
on Pixel 9, Exynos 9810 and Galaxy A23 5G (`v0.9.0+`) via our signed `prctl`
protocol, and also works on other **rooted or Shizuku-enabled Android devices**.

<div class="buttons">
<a class="button accent" href="https://github.com/wonderful-mobile/wonderful_manager/releases/download/v1.0.0-beta1/Wonderful_Kernel_Manager_v1.0.0-beta1.apk" target="_blank" rel="noopener">Download APK (v1.0.0-beta1)</a>
<a class="button" href="https://github.com/wonderful-mobile/wonderful_manager/releases" target="_blank" rel="noopener">All GitHub Releases</a>
<a class="button" href="@docs/wonderful-manager/">Manager docs</a>
<a class="button" href="https://github.com/wonderful-mobile/wonderful_manager" target="_blank" rel="noopener">Source code</a>
</div>

<details><summary>APK verification · 2026-12-23 UTC</summary><p>SHA-256 <code>65f63cb2d461d7384c00a5ce673d57ab691aa75b6a819a48b143bbc05227e606</code></p></details>

The public APK is **beta1**. <a href="@guides/wonderful-manager/#beta2">Beta2 testing</a> adds a dedicated **Benchmarks & FPS** page and shows memory stalls and MGLRU status under **Monitor & RAM Cleaner**.

## What access do I need?

| Access | Available where supported |
|---|---|
| Read only | Public device information and basic telemetry |
| Shizuku via ADB | Android logs, process actions and display settings |
| Shizuku with root | Kernel tuning, charging controls and diagnostics |
| Direct root | Root controls and the AnyKernel3 flasher |

On A23 5G, beta2’s **Bypass Soft** changes how Manager adjusts performance profiles. Samsung and Qualcomm cooling remain active. Charge suspension alone cannot confirm electrical isolation. Use <a href="@guides/wonderful-kernel/samsung-a23xq/#smart">TWRP for a Smart migration</a>.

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
<figure>
<img src="../assets/screenshots/overview-a23xq.png" alt="Wonderful Kernel Manager on Samsung Galaxy A23 5G" loading="lazy">
<figcaption>Samsung Galaxy A23 5G (Snapdragon 695 · Full support)</figcaption>
</figure>
</div>

## Device support

| Target | Mode | What works |
|---|---|---|
| **Google Pixel 9 series** (`zumapro`) | **Full Wonderful support** | ECDSA P-256 signed build badge, root-only `prctl` supercall, live ODPM power rails, read-only ASV/ECT FV tables, hardware bypass/wattage/voltage/stop charging, Mali-G715 DVFS &amp; VM/iDroid mode, boot-only pKVM &harr; nVHE toggle, thermal controls, CPU/ZRAM/I/O/TCP, script modules, per-app profiles and flasher. |
| **Samsung Exynos 9810** (Note 9 / S9 / S9+) | **Full Wonderful support** | ECDSA P-256 signed build badge, root-only `prctl` supercall, live CPU/GPU/MIF/INT undervolting &amp; FV tables, hardware charge bypass &amp; limits, Mali-G72 DVFS, Exynos TMU/IPA thermal modes, EL2 KVM tuning, script modules, per-app profiles and flasher. |
| **Samsung Galaxy A23 5G** (`a23xq`) | **Full Wonderful support** | ECDSA P-256 signed build badge (`v0.9.0+`), root-only `prctl` supercall, CPU cluster frequencies &amp; governors (`walt`/`schedutil`), Adreno 619 KGSL GPU (`devfreq`, throttling, adrenoboost, clocks), ZRAM/MGLRU/I/O/BBRv3, stock charging toggles, audited script modules, per-app profiles, CPU time-in-state, wakeup sources, log viewer and kernel flasher. |
| **Other Android phones** | **Superuser / root or Shizuku** | Standard sysfs tuning across Snapdragon (Adreno KGSL / WALT), Mali/Exynos/Tensor and generic `devfreq` devices (Root or Shizuku Root), plus `logcat`, process control, refresh-rate/animation overrides and richer telemetry via Shizuku ADB mode. |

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
