from argparse import ArgumentParser
import json
from os import path


if __name__ == '__main__':
    ap = ArgumentParser()
    ap.add_argument("-f", "--file", dest="file", default="")
    ap.add_argument("-b", "--branch", dest="branch", default="")
    ap.add_argument("-v", "--version", dest="version", default="")

    args = ap.parse_args()

    if path.exists(args.file):
        with open(args.file, "r") as f:
            versions = json.load(f)
    else:
        versions = {}

    versions[args.branch] = args.version

    with open(args.file, "w") as f:
        json.dump(versions, f, indent=2)

