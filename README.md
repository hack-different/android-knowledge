# Android Knowledge

Look up an Android product by model, device identifier or marketing name, or map an Android build ID to an AOSP tag. The [Hack Different catalog](https://hackdiffe.rent/knowledge.html) also includes Apple device trees.

## December 21, 2026 snapshot

| Collection | Records | Source |
| --- | ---: | --- |
| [devices](_data/devices.yaml) `devices` | 55,155 | [Google Play supported devices](https://storage.googleapis.com/play_public/supported_devices.csv) |
| [devices](_data/devices.yaml) `codenames` | 56 | AOSP device names and identifiers |
| [releases](_data/releases.yaml) `releases` | 38 | [AOSP versions, API and CTS levels](https://source.android.com/docs/setup/reference/build-numbers) |
| [releases](_data/releases.yaml) `builds` | 1,041 | AOSP build IDs, source tags, versions, devices and patch levels |
| [releases](_data/releases.yaml) `honeycomb_builds` | 12 | AOSP Honeycomb tags |

Google Play lists individual variants. Match the whole tuple of brand, name, device and model to distinguish them. Empty strings preserve missing source values. A model can map to several devices. API levels and other identifiers stay quoted strings, to preserve minor versions and historical NDK labels. Patch dates describe builds and do not establish the patch level of any particular handset.

For example, run `yq '.devices[] | select(.device == "panther")' _data/devices.yaml` or `yq '.builds[] | select(.build == "DRC92")' _data/releases.yaml`.

## Platform reference

The YAML files in [`_data`](_data) describe the Android platform itself, built from the Android Open Source Project in the same layout as [apple-knowledge](https://github.com/hack-different/apple-knowledge/tree/main/_data). Each file opens with a `metadata` block naming its collections. See [CONTRIBUTING](CONTRIBUTING.md#add-reference-data) for the format.

| Area | Covers | Files |
| --- | --- | --- |
| System services | Binder services that system_server and Mainline modules register with servicemanager | [system_services](_data/system_services.yaml) |
| Native daemons and init | init's boot stages, triggers and `.rc` language, ueventd, and native daemons started from `.rc` files | [init](_data/init.yaml), [daemons](_data/daemons.yaml) |
| Partitions and storage | Standard partitions, super metadata, fstab format and flags, and the runtime directory layout | [partitions](_data/partitions.yaml), [storage](_data/storage.yaml) |
| Boot chain and updates | Android Verified Boot, `androidboot.*` arguments, the fastboot protocol, and A/B and Virtual A/B OTA updates | [avb](_data/avb.yaml), [boot_args](_data/boot_args.yaml), [fastboot](_data/fastboot.yaml), [ota](_data/ota.yaml) |
| HALs and modules | HAL interfaces in the framework compatibility matrices, and APEX modules | [hals](_data/hals.yaml), [apex](_data/apex.yaml) |
| Security and properties | Platform permissions, AIDs, SELinux policy, Keystore and KeyMint, and system properties | [permissions](_data/permissions.yaml), [aids](_data/aids.yaml), [selinux](_data/selinux.yaml), [keystore](_data/keystore.yaml), [properties](_data/properties.yaml) |
| Glossary | Android platform and reverse engineering terms and acronyms, linked to the files above | [terms](_data/terms.yaml) |

For example, run `yq '.metadata.collections' _data/*.yaml` to list what each file holds.

## Tools

Android reverse engineering tools, also listed with categories and licenses in [`_data/resources.yaml`](_data/resources.yaml). Commercial tools are marked.

### App static analysis and decompilers

* [`skylot/jadx`](https://github.com/skylot/jadx) - Dex to Java decompiler with a GUI, CLI and plugin API; the default first stop for reading an APK (Apache-2.0)
* [`iBotPeaches/Apktool`](https://github.com/iBotPeaches/Apktool) - Decodes an APK resources and manifest to near-original form and smali, then rebuilds it (Apache-2.0)
* [`google/smali`](https://github.com/google/smali) - smali / baksmali assembler and disassembler for dex; Google's maintained fork of JesusFreke/smali (BSD-3-Clause)
* [`ThexXTURBOXx/dex2jar`](https://github.com/ThexXTURBOXx/dex2jar) - Maintained fork of pxb1988/dex2jar: converts dex to Java class files for JVM decompilers (Apache-2.0)
* [`androguard/androguard`](https://github.com/androguard/androguard) - Python library and CLI for parsing APK, dex and binary XML, with call graphs and analysis (Apache-2.0)
* [`Vineflower/vineflower`](https://github.com/Vineflower/vineflower) - Modern Java decompiler (Fernflower fork); pairs with dex2jar output or as a jadx alternative (Apache-2.0)
* [`Col-E/Recaf`](https://github.com/Col-E/Recaf) - Java bytecode editor and decompiler front end that also opens Android dex and APK files (MIT)
* [`Konloch/bytecode-viewer`](https://github.com/Konloch/bytecode-viewer) - APK, dex and JAR viewer that shows several decompilers side by side (GPL-3.0)
* [JEB Decompiler](https://www.pnfsoftware.com/jeb/) - Commercial dex, native and APK decompiler and debugger from PNF Software (commercial)
* [`CalebFenton/simplify`](https://github.com/CalebFenton/simplify) - Generic Android deobfuscator that executes dex in a virtual machine and simplifies the result (Apache-2.0)
* [`rednaga/APKiD`](https://github.com/rednaga/APKiD) - Identifies packers, protectors, obfuscators and the compiler that built an APK or dex (PEiD for Android) (GPL-3.0 or commercial)
* [`quark-engine/quark-engine`](https://github.com/quark-engine/quark-engine) - Rule-based Android malware scoring engine that maps behaviors onto Dalvik bytecode (GPL-3.0)
* [`MobSF/Mobile-Security-Framework-MobSF`](https://github.com/MobSF/Mobile-Security-Framework-MobSF) - All-in-one static and dynamic analysis framework for APK, AAB and IPA files (GPL-3.0)
* [`evilpan/jni_helper`](https://github.com/evilpan/jni_helper) - Finds JNI function signatures in an APK and applies them in Ghidra, IDA or Binary Ninja
* [`Ayrx/JNIAnalyzer`](https://github.com/Ayrx/JNIAnalyzer) - Ghidra extension with scripts for analysing Android NDK libraries and JNI types (Binary Ninja port available)

### APK editing, signing and bundles

* [`APKLab/APKLab`](https://github.com/APKLab/APKLab) - VS Code extension wrapping apktool, jadx and signing for decode, edit, rebuild and patch (AGPL-3.0)
* [`REAndroid/APKEditor`](https://github.com/REAndroid/APKEditor) - Decompiles, edits, merges split APKs and rebuilds without apktool (Apache-2.0)
* [`patrickfav/uber-apk-signer`](https://github.com/patrickfav/uber-apk-signer) - Signs, zipaligns and verifies one or many APKs with v1 to v4 schemes (Apache-2.0)
* [`google/bundletool`](https://github.com/google/bundletool) - Official tool for building and converting Android App Bundles (.aab) and APK sets (Apache-2.0)
* [`shroudedcode/apk-mitm`](https://github.com/shroudedcode/apk-mitm) - Patches an APK to trust user CAs and drop certificate pinning for HTTPS inspection (MIT)

### Disassemblers

* [Ghidra](https://github.com/NationalSecurityAgency/ghidra) - Open-source SRE suite; loads dex, ELF .so and Android kernel images (Apache-2.0)
* [IDA Pro](https://hex-rays.com/ida-pro/) - Commercial disassembler and decompiler with dex and ARM64 support (commercial)
* [Binary Ninja](https://binary.ninja) - Commercial reverse engineering platform; strong for native Android libraries (commercial)
* [`radareorg/radare2`](https://github.com/radareorg/radare2) - Command-line reversing framework with dex, ELF and ARM support (LGPL-3.0)
* [`rizinorg/cutter`](https://github.com/rizinorg/cutter) - Qt reversing GUI on rizin, with a Ghidra decompiler plugin (GPL-3.0)

### Dynamic analysis and instrumentation

* [`frida/frida`](https://github.com/frida/frida) - Dynamic instrumentation toolkit: inject JavaScript into Android apps and native processes (wxWindows-3.1)
* [`sensepost/objection`](https://github.com/sensepost/objection) - Frida-powered runtime exploration: pinning bypass, root detection bypass, heap and filesystem access (GPL-3.0)
* [`nowsecure/r2frida`](https://github.com/nowsecure/r2frida) - Joins radare2 and Frida to inspect and patch live processes (MIT)
* [`hluwa/frida-dexdump`](https://github.com/hluwa/frida-dexdump) - Finds and dumps dex files from memory to defeat packers (GPL-3.0)
* [`Ch0pin/medusa`](https://github.com/Ch0pin/medusa) - Modular Frida framework for runtime testing and malware analysis of Android and iOS apps (GPL-3.0)
* [`m0bilesecurity/RMS-Runtime-Mobile-Security`](https://github.com/m0bilesecurity/RMS-Runtime-Mobile-Security) - Web UI for Frida to trace, hook and inspect Android and iOS apps at runtime (GPL-3.0)
* [`nccgroup/house`](https://github.com/nccgroup/house) - Web UI for Frida hooking and method tracing on Android (MIT)
* [`FrenchYeti/dexcalibur`](https://github.com/FrenchYeti/dexcalibur) - Frida-based dynamic analysis platform for Android apps; v2 is renamed Reversense (AGPL-3.0)
* [`WithSecureLabs/drozer`](https://github.com/WithSecureLabs/drozer) - Attack-surface tool for exported activities, services, providers and broadcast receivers over IPC (BSD-3-Clause)
* [`foundryzero/binder-trace`](https://github.com/foundryzero/binder-trace) - Intercepts and parses Binder transactions: Wireshark for Binder (MIT)
* [`Genymobile/scrcpy`](https://github.com/Genymobile/scrcpy) - Mirrors and controls an Android device over adb with low latency (Apache-2.0)

### Root and hooking frameworks

* [`topjohnwu/Magisk`](https://github.com/topjohnwu/Magisk) - Systemless root by patching boot or init_boot, with modules, Zygisk and magiskboot (GPL-3.0)
* [`tiann/KernelSU`](https://github.com/tiann/KernelSU) - Kernel-based root for Android GKI devices, with modules (GPL-3.0)
* [`bmax121/APatch`](https://github.com/bmax121/APatch) - Kernel patch based root (KernelPatch) for ARM64 kernels without source (GPL-3.0)
* [`LSPosed/LSPosed`](https://github.com/LSPosed/LSPosed) - Xposed framework on Zygisk / Riru for hooking Java methods system-wide; active again in the v2.x series
* [`NVISOsecurity/AlwaysTrustUserCerts`](https://github.com/NVISOsecurity/AlwaysTrustUserCerts) - Magisk / KernelSU module that copies user CAs into the system store

### Network interception

* [`mitmproxy/mitmproxy`](https://github.com/mitmproxy/mitmproxy) - Scriptable HTTPS interception proxy (MIT)
* [`httptoolkit/httptoolkit`](https://github.com/httptoolkit/httptoolkit) - HTTP(S) interception with one-click Android device and emulator setup
* [Burp Suite](https://portswigger.net/burp) - Commercial (with free Community edition) web and API interception proxy (commercial)
* [`emanuele-f/PCAPdroid`](https://github.com/emanuele-f/PCAPdroid) - On-device traffic capture and TLS decryption without root, using a VPN service (GPL-3.0)

### Emulation and virtualization

* [Android Emulator](https://developer.android.com/studio/run/emulator) - Official QEMU-based emulator in Android Studio; Google APIs images without Play Store can be rooted with adb root
* [`google/android-cuttlefish`](https://github.com/google/android-cuttlefish) - Host packages for Cuttlefish, the configurable virtual Android device that runs AOSP builds in crosvm or QEMU (Apache-2.0)
* [`newbit1/rootAVD`](https://github.com/newbit1/rootAVD) - Roots Android Studio emulator images with Magisk (GitHub copy archived; development moved to GitLab) (GPL-3.0)
* [Genymotion](https://www.genymotion.com) - Commercial Android emulator for desktop and cloud (commercial)
* [Corellium](https://www.corellium.com) - Commercial ARM virtualization of Android and iOS devices for security research (commercial)
* [`zhkl0228/unidbg`](https://github.com/zhkl0228/unidbg) - Emulates Android ARM32 / ARM64 native libraries (and iOS) on Unicorn to call JNI functions without a device (Apache-2.0)
* [`qilingframework/qiling`](https://github.com/qilingframework/qiling) - Cross-platform binary emulation framework on Unicorn, with Linux / Android ELF support (GPL-2.0)
* [`AeonLucid/AndroidNativeEmu`](https://github.com/AeonLucid/AndroidNativeEmu) - Partly emulates Android native libraries and JNI on Unicorn (educational) (GPL-3.0)

### Firmware, OTA and boot images

* [`ssut/payload-dumper-go`](https://github.com/ssut/payload-dumper-go) - Fast extractor for partition images from A/B OTA payload.bin (Apache-2.0)
* [`vm03/payload_dumper`](https://github.com/vm03/payload_dumper) - Python payload.bin extractor for full and incremental OTAs
* [`cfig/Android_boot_image_editor`](https://github.com/cfig/Android_boot_image_editor) - Unpacks and repacks boot, vendor_boot, init_boot, dtbo, vbmeta and super images (Apache-2.0)
* [osm0sis Android Image Kitchen](https://xdaforums.com/t/tool-android-image-kitchen-unpack-repack-kernel-ramdisk-win-android-linux-mac.2073775/) - Unpack and repack kernel and ramdisk of boot and recovery images
* [`LonelyFool/lpunpack_and_lpmake`](https://github.com/LonelyFool/lpunpack_and_lpmake) - Standalone build of AOSP lpunpack and lpmake for dynamic partition super images
* [`sebaubuntu-python/dumpyara`](https://github.com/sebaubuntu-python/dumpyara) - Dumps a vendor firmware package into a browsable tree of partitions and files (GPL-3.0)
* [`AndroidDumps/Firmware_extractor`](https://github.com/AndroidDumps/Firmware_extractor) - Extracts images from many vendor firmware archive formats (GPL-3.0)
* [`bkerler/oppo_decrypt`](https://github.com/bkerler/oppo_decrypt) - Decrypts Oppo .ofp and OnePlus .ops firmware
* [`marin-m/vmlinux-to-elf`](https://github.com/marin-m/vmlinux-to-elf) - Turns a raw or compressed kernel image into an ELF with recovered kallsyms symbols (GPL-3.0)

### Bootrom, flashing and kernel

* [`bkerler/edl`](https://github.com/bkerler/edl) - Qualcomm Emergency Download (EDL, Sahara / Firehose) client for flashing and reading (GPL-3.0)
* [`bkerler/mtkclient`](https://github.com/bkerler/mtkclient) - MediaTek BROM / preloader client: dump, flash, unlock, bypass SLA / DAA (GPL-3.0)
* [`Benjamin-Dobell/Heimdall`](https://github.com/Benjamin-Dobell/Heimdall) - Open-source flashing tool for Samsung Download (Odin) mode (MIT)
* [`google/syzkaller`](https://github.com/google/syzkaller) - Coverage-guided kernel fuzzer, widely used on Android kernels (Apache-2.0)
* [`F8LEFT/SoFixer`](https://github.com/F8LEFT/SoFixer) - Rebuilds section headers of a native .so dumped from memory (BSD-3-Clause)

### Cross-platform app frameworks

* [`Perfare/Il2CppDumper`](https://github.com/Perfare/Il2CppDumper) - Recovers classes, methods and strings from Unity IL2CPP libil2cpp.so and global-metadata.dat (MIT)
* [`vfsfitvnm/frida-il2cpp-bridge`](https://github.com/vfsfitvnm/frida-il2cpp-bridge) - Frida module to trace and hook Unity IL2CPP games at runtime (MIT)
* [`worawit/blutter`](https://github.com/worawit/blutter) - Flutter libapp.so reversing tool that recovers Dart objects and generates Frida scripts (MIT)
* [`Impact-I/reFlutter`](https://github.com/Impact-I/reFlutter) - Patches the Flutter engine to dump Dart offsets and route traffic to a proxy (GPL-3.0)
* [`P1sec/hermes-dec`](https://github.com/P1sec/hermes-dec) - Disassembler and decompiler for React Native Hermes bytecode (index.android.bundle) (AGPL-3.0)

### AI-assisted reversing (MCP / LLM)

* [`zinja-coder/jadx-ai-mcp`](https://github.com/zinja-coder/jadx-ai-mcp) - jadx plugin plus MCP server so an LLM can browse and query a decompiled APK (Apache-2.0)
* [`zinja-coder/apktool-mcp-server`](https://github.com/zinja-coder/apktool-mcp-server) - MCP server over apktool for manifest, resource and smali analysis by an LLM (Apache-2.0)
* [`Qtty/jadx-mcp-server`](https://github.com/Qtty/jadx-mcp-server) - Standalone MCP server that decompiles and searches APKs through the jadx library
* [`mobile-next/mobile-mcp`](https://github.com/mobile-next/mobile-mcp) - MCP server that drives Android devices and emulators (and iOS) through accessibility trees and screenshots (Apache-2.0)
* [`LaurieWired/GhidraMCP`](https://github.com/LaurieWired/GhidraMCP) - Ghidra MCP server, useful for native Android libraries (Apache-2.0)
* [`mrexodia/ida-pro-mcp`](https://github.com/mrexodia/ida-pro-mcp) - IDA Pro MCP server (idalib-mcp recommended for headless use) (MIT)

### Guides and curated lists

* [OWASP Mobile Application Security Testing Guide (MASTG)](https://github.com/OWASP/mastg)
* [Maddie Stone: Android App Reverse Engineering 101 workshop](https://github.com/maddiestone/AndroidAppRE)
* [android-security-awesome (curated list)](https://github.com/ashishb/android-security-awesome)
* [Awesome Android Reverse Engineering (curated list)](https://github.com/user1342/Awesome-Android-Reverse-Engineering)
* [awesome-mobile-re-mcp-skills (AI / MCP tools for mobile RE)](https://github.com/muyang520/awesome-mobile-re-mcp-skills)

## Updating

Install PyYAML (`pip install pyyaml`), run `python3 refresh.py` with Python 3.10 or newer, then `python3 -m unittest`. The script rewrites `_data/devices.yaml` and `_data/releases.yaml`. For offline reproduction supply the original UTF-16 CSV and AOSP HTML as positional arguments. Compare the `source_sha256` checksums in each file's metadata, review upstream changes and update the counts before committing.

Android documentation tables adapted from the Android Open Source Project, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Columns were renamed, HTML removed and whitespace normalized. Google Play device identifiers are attributed separately above.
