# PolygLOtL / Mode / EXE
- prepending of Windows Executable (`.exe`)
- `msedge.exe`, `msedge_proxy.exe` and `msedgewebview2.exe` require that no instance of `msedge.exe` nor `msedgewebview2.exe` is running prior lotl execution &rarr; ensure by running `taskkill /im msedge.exe /f` and `taskkill /im msedgewebview2.exe /f`
