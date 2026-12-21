#!/usr/bin/env python3
"""Decode Linux octal permissions including setuid setgid and sticky bits"""
import sys
import stat
import re

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 chmod-explain.py OCTAL_MODE")
    print(__doc__)
    print('Pass one mode or pipe the output of stat -c %a. Lowercase s or t includes execute, uppercase S or T indicates the special bit without execute. No files are modified.')
    print('Example: python3 chmod-explain.py 2750')
    sys.exit(0)

if len(sys.argv) > 2:
    sys.exit('Expected a single octal mode')
s = sys.argv[1] if len(sys.argv) == 2 else sys.stdin.read().strip()
if not re.fullmatch('[0-7]{1,4}',s):
    sys.exit('Expected one to four octal digits')
mode = int(s,8)
print(stat.filemode(stat.S_IFREG | mode)[1:])
for bit,name in [(stat.S_ISUID,'setuid'),(stat.S_ISGID,'setgid'),(stat.S_ISVTX,'sticky')]:
    if mode & bit:
        print(name)
