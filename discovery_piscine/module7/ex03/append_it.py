#!/usr/bin/env python3

import sys

args = sys.argv[1:]

if len(args) == 0:
    print("none")

for arg in args:
    if arg[-3:].find("ism") == 0:
        continue
    print(arg + "ism")
