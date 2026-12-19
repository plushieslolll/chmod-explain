#!/usr/bin/env python3
"""Decode Linux octal permissions including setuid setgid and sticky bits"""
import sys
import stat
import re
s = sys.argv[1]
if not re.fullmatch('[0-7]{3,4}',s):
    sys.exit('Expected three or four octal digits')
mode = int(s,8)
print(stat.filemode(stat.S_IFREG | mode)[1:])
for bit,name in [(stat.S_ISUID,'setuid'),(stat.S_ISGID,'setgid'),(stat.S_ISVTX,'sticky')]:
    if mode & bit:
        print(name)
