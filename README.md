# hypdecrypt

> [!CAUTION]
> This repository contains no copyrighted assets and is intended solely for educational and research documentation.

Open two files shipped inside an anime game launcher: `app.conf.dat` and `feapp.dat`.

- **`app.conf.dat`** — launcher configuration (AES-256-CBC encrypted)
- **`feapp.dat`** — offline front-end bundle (ZipCrypto encrypted)

## Little background

The anime game launcher is built on Qt 5.15 as the native shell, with Chromium Embedded Framework rendering the UI via QCefView. The front-end is a Vue 3 single-page application bundled with webpack, normally loaded live. The local files are offline fallbacks bundled inside the installer.

### app.conf.dat

Encrypted with AES-256-CBC. Its structure should be:

| Bytes 0–255 | Bytes 256–271 | Bytes 272–end |
|---|---|---|
| RSA-2048 PKCS1v15/SHA-256 signature | AES IV (16 bytes, plaintext) | AES-256-CBC ciphertext |

The AES key is a 256-bit value stored in Base64 format inside a DLL called something like `xxBase.dll`. The key is 32 bytes long, which in Base64 encoding produces a string of 44 characters (43 characters followed by a = padding character). It's not difficult to find if you know what to look for.

The decrypted payload is a JSON config object, and it contains `FE.PackageKey`, the ZIP password for `feapp.dat`.

### feapp.dat

A standard ZIP archive encrypted with ZipCrypto using `FE.PackageKey` from `app.conf.dat` as the password. Once the config is decrypted, extracting the bundle is straightforward.

## Getting the files

The two files live inside the anime game launcher installer. 

You can extract it easily with 7-Zip:

```
7z x animegamelauncher_install_xxxxxxxxxxxx.exe -oinstaller
```

The files you need will probably be at:
```
installer/<version>/app.conf.dat
installer/<version>/resources/feapp.dat
```

## Requirements

You will only need Python with pycryptodome, just use:
```
pip install -r requirements.txt
```

## Script usage

```
python3 decrypt.py --conf  /path/to/app.conf.dat --feapp /path/to/feapp.dat --aes-key <base64_key>
```
