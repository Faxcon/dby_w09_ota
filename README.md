# ROM updates for the Huawei MatePad 11 (DBY-W09)

Update lists and packages of unofficial Android ROMs for the Huawei MatePad 11 (2021), model **DBY-W09**.
The updater app of each ROM reads its list from here. The packages are under [Releases](../../releases).

These are unofficial builds. They are not made or supported by Huawei or by the projects whose ROMs are built here.

## Lists

Each ROM and Android version has a list of its own, so that a tablet only sees packages made for it.

| List | ROM |
|:---|:---|
| [`lineage-24.0.json`](lineage-24.0.json) | LineageOS 24.0 (Android 17) |

An empty list (`[]`) means that no update has been published yet.

## Check a package before you install it

The packages are signed with a private key. Its certificate has this SHA-256 fingerprint:

```
98:79:A8:3E:BA:A4:92:22:9B:0D:3E:39:68:4C:C0:B9:FE:0A:51:D0:FE:0F:22:D2:C1:5D:A0:4C:6C:63:D6:8B
```

Download [`verify_ota.py`](verify_ota.py) and run it on the package. It needs Python 3 and OpenSSL:

```bash
python3 verify_ota.py package.zip
```

It must print `OK: signed with the release key of this project.` Do not install the package if it prints anything else.

A SHA-256 sum next to a download only shows that the file arrived intact. It does not show who made it.

## Before you install

- Only for the **DBY-W09**. Do not install these packages on another model.
- Make a backup of your data first. You install at your own risk.
- Read the notes of the release. They describe what works, what does not, and how to install it.

## Source code

- Kernel: [Faxcon/dby-w09-4.0](https://github.com/Faxcon/dby-w09-4.0)
- Device tree: [Faxcon/android_device_huawei_dby_w09](https://github.com/Faxcon/android_device_huawei_dby_w09)
