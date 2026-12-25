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

For example, run `yq '.metadata.collections' _data/*.yaml` to list what each file holds.

## Updating

Install PyYAML (`pip install pyyaml`), run `python3 refresh.py` with Python 3.10 or newer, then `python3 -m unittest`. The script rewrites `_data/devices.yaml` and `_data/releases.yaml`. For offline reproduction supply the original UTF-16 CSV and AOSP HTML as positional arguments. Compare the `source_sha256` checksums in each file's metadata, review upstream changes and update the counts before committing.

Android documentation tables adapted from the Android Open Source Project, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Columns were renamed, HTML removed and whitespace normalized. Google Play device identifiers are attributed separately above.
