#! /usr/bin/env python3
import sys
from datetime import datetime as dt

name = sys.argv[1]
current_time = dt.now().astimezone()
print(f"Hello {name}, right now the time is {current_time.strftime('%c')}")
