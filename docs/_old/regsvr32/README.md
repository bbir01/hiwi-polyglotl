# PolygLOtL / regsvr32.exe
## proof of concept
- scriptlet execution: `regsvr32.exe /s /n /i:poc.sct scrobj.dll`
- dll execution: `regsvr32.exe /s /n /i poc.dll`
- dll?
## trivia
- https://youtu.be/bsv0fV5eATE?si=zea6bg7_s8xaeRZK&t=127
- scrobj.dll is unable to execute files containing unicode characters (e.g. polyglot audio files)
