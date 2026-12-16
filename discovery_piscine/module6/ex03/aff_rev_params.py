#!/usr/bin/env python3

#!/usr/bin/env python3

import sys

if len(sys.argv) > 2:
    for param in sys.argv[1:][::-1]:
        print(param)
else:
    print("none")
