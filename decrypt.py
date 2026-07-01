import argparse
from pathlib import Path
from src.config import decrypt_config
from src.feapp import extract_feapp

def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--conf", required=True, type=Path)
    p.add_argument("--feapp", required=True, type=Path)
    p.add_argument("--aes-key", required=True, dest="aes_key")
    return p.parse_args()

def main():
    args = parse_args()
    out_json = args.conf.parent / "app_conf.json"
    conf = decrypt_config(args.conf, args.aes_key, out_json)
    package_key = conf.get("FE", {}).get("PackageKey")
    out_dir = args.feapp.parent / "feapp_decrypted"
    extract_feapp(args.feapp, package_key, out_dir)

if __name__ == "__main__":
    main()
