import base64
import json
from pathlib import Path
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

def decrypt_config(conf_path: Path, aes_key_b64: str, out_path: Path) -> dict:
    key = base64.b64decode(aes_key_b64)
    data = conf_path.read_bytes()
    iv         = data[256:272]
    ciphertext = data[272:]
    cipher    = AES.new(key, AES.MODE_CBC, iv)
    plaintext = unpad(cipher.decrypt(ciphertext), AES.block_size)
    conf = json.loads(plaintext)
    out_path.write_text(json.dumps(conf, indent=2, ensure_ascii=False))
    print(f"Written to {out_path}")

    return conf
