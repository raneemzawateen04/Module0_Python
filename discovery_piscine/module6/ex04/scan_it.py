#!/usr/bin/env python3

import sys
import re

if len(sys.argv) == 3 and sys.argv[1] != "":
    matches = re.findall(re.escape(sys.argv[1]), sys.argv[2])

    if len(matches) > 0:
        print(len(matches))
    else:
        print("none")
else:
    print("none")
