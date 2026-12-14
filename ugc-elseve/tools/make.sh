#!/usr/bin/env bash
# Rebuild, grade and check one project. usage: tools/make.sh v1-deal deal
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
python3 -I "$here/build.py" "$1" "$2"
"$here/grade.sh" "$1" "$2" >/dev/null
cd "$1" && hyperframes check --json 2>/dev/null | python3 -c "
import json,sys
s=sys.stdin.read(); d,_=json.JSONDecoder().raw_decode(s[s.index('{'):])
def walk(x):
  if isinstance(x,dict):
    if 'severity' in x and 'code' in x: print(' ',x['severity'],x['code'],'|',x.get('message','')[:170],'|',x.get('selector',''),x.get('time',''))
    for v in x.values(): walk(v)
  elif isinstance(x,list): [walk(v) for v in x]
walk(d); print('  ok =',d.get('ok'))"
