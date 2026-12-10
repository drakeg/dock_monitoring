"""Trusted local installation commands; never expose bootstrap as a public route."""
import argparse
import getpass
import json
import os
from store import Store

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--database", required=True)
    commands = parser.add_subparsers(dest="command", required=True)
    owner = commands.add_parser("create-owner")
    owner.add_argument("username")
    branding = commands.add_parser("import-branding")
    branding.add_argument("profile")
    commands.add_parser("export-branding")
    args = parser.parse_args()
    os.umask(0o077)
    store = Store(args.database)
    if args.command == "create-owner":
        password = getpass.getpass("Owner password: ")
        if password != getpass.getpass("Confirm password: "):
            parser.error("Passwords do not match")
        if not store.bootstrap(args.username, password):
            parser.error("Owner already exists")
        print("Owner created")
    elif args.command == "import-branding":
        with open(args.profile, encoding="utf-8") as source:
            store.save_branding(json.load(source))
        print("Branding saved")
    else:
        print(json.dumps(store.load_branding(), indent=2))

if __name__ == "__main__":
    main()
