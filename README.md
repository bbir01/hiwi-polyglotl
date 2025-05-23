# PolygLOtL: polyglot (audio) files using living-off-the-land binary proxy execution techniques

## usage
- build docker image: `./build.sh`
- usage: `./polyglotl.sh [-h] filename {mshta} {append,prepend,split}`
- put input files in `./io/*`
- prepending/appending works for general file types
- split mode is only supported for mshta `audio/mpeg` (`*.mp3`) and `audio/ogg` (`*.ogg`) files

## PoCs
- complete list of executable living-off-the-land binaries, scripts and libraries: https://lolbas-project.github.io/#/execute
- payload is delivered as polyglot audio file (e.g. playable mp3 file), a working proof of concept is provided plus implemented generator:

### execution of payloads delivered via audio files
| execution example | polyglot format | proof of concept | command to generate example | reference |
| --- | --- | --- | --- | --- |
| `bash.exe -c "conhost.exe <file>.[mp3/ogg]"`| [[PoE](./docs/polyglots/poe.md)] | [[example](./io/)] | `./polyglotl.sh <file>.[mp3/ogg] bash prepend` | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Bash/)] [[view details](./docs/bash.exe.md)] |
| `conhost.exe <file>.[mp3/ogg]` | [[PoE](./docs/polyglots/poe.md)] | [[example](./io/)] | `./polyglotl.sh <file>.[mp3/ogg] conhost prepend` | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Conhost/)] [[view details](./docs/conhost.exe.md)] |
| `control.exe <file>.[mp3/ogg]` | [[PoD](./docs/polyglots/pod.md)] | [[example](./io/)] | `./polyglotl.sh <file>.[mp3/ogg] control prepend` | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Control/)] [[view details](./docs/control.exe.md)] |
| `forfiles.exe /p C:\Windows\System32 /m notepad.exe /c "conhost.exe <file>.[mp3/ogg]"` | [[PoE](./docs/polyglots/poe.md)] | [[example](./io/)] | `./polyglotl.sh <file>.[mp3/ogg] forfiles prepend` | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Forfiles/)] [[view details](./docs/forfiles.exe.md)] |
| `InstallUtil.exe /U <file>.[mp3/ogg]` | [[PoD](./docs/polyglots/pod.md)] | [[example](./io/)] | `./polyglotl.sh <file>.[mp3/ogg] installutil prepend` | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Installutil/)] [[view details](./docs/installutil.exe.md)] |
| `Mshta.exe <file>.[mp3/ogg]` | [[IoHTA](./docs/polyglots/iohta.md)] | [[example](./io/)] | `./polyglotl.sh <file>.[mp3/ogg] mshta [prepend/append/split]` | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Mshta/)] [[view details](./docs/mshta.exe.md)] [[T1218.005](https://attack.mitre.org/techniques/T1218/005/)] |
| `Regsvr32.exe /s /n /i <file>.[mp3/ogg]` | [[PoD](./docs/polyglots/pod.md)] | [[example](./io/)] | `./polyglotl.sh <file>.[mp3/ogg] regsvr32 prepend` | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Regsvr32/)] [[view details](./docs/regsvr32.exe.md)] |
| `Rundll32.exe <file>.[mp3/ogg],DllInstall` | [[PoD](./docs/polyglots/pod.md)] | [[example](./io/)] | `./polyglotl.sh <file>.[mp3/ogg] rundll32 prepend` | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Rundll32/)] [[view details](./docs/rundll32.exe.md)] |

### considered but found not applicable
| executable | not possible using audio files | reference |
| --- | --- | --- |
| `AddinUtil.exe` | specific filename required | [[view details](https://lolbas-project.github.io/lolbas/Binaries/Addinutil/)] |
| `At.exe` | task scheduler | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/At/)] |
| `Atbroker.exe` | execution via registry | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Atbroker/)] |
| `Bitsadmin.exe` | job configuration required | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Bitsadmin/)] |
| `CertOC.exe ` | Windows Server only | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Certoc/)] |
| `Cmstp.exe ` | .inf-file required to execute .sct-file (scriptlet using `scrobj.dll`) | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Cmstp/)] |
| `CustomShellHost.exe` | only execution of `explorer.exe` | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/CustomShellHost/)] |
| `Diantz.exe` | .ddf-file required | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Diantz/)] |
| `Diskshadow.exe` | Windows Server only | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Diskshadow/)] |
| `Dnscmd.exe` | Windows Server only | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Dnscmd/)] |
| `Explorer.exe` | will play audio files, no execution | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Explorer/)] |
| `Extexport.exe` | will execute dll file with specific name | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Extexport/)] |
| `Fsutil.exe` | will execute exe file with specific name | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Fsutil/)] |
| `Gpscript.exe` | group policy script execution | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Gpscript/)] |
| `Hh.exe` | will execute chm files, audio files will be downloaded | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Hh/)] [[T1218.001](https://attack.mitre.org/techniques/T1218/001/)] |
| `Ie4uinit.exe` | will execute inf file with specific name | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Ie4uinit/)] |
| `iediagcmd.exe` | will execute exe file with specific name/location | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Iediagcmd/)] |
| `Infdefaultinstall.exe` | .inf-file required to execute .sct-file (scriptlet using `scrobj.dll`) | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Infdefaultinstall/)] |
| `Makecab.exe` | .ddf-file required | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Makecab/)] |
| `Msconfig.exe` | will execute xml file with specific name/location | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Msconfig/)] |
| `OfflineScannerShell.exe` | will execute dll file with specific name | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/OfflineScannerShell/)] |
| `Pnputil.exe` | will execute inf file | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Pnputil/)] |
| `Provlaunch.exe` | execute command from registry | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Provlaunch/)] |
| `Runonce.exe` | execute command from registry | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Runonce/)] |
| `Schtasks.exe` | task scheduler | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Schtasks/)] |
| `Setres.exe` | will execute exe file with specific name | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Setres/)] |
| `Stordiag.exe` | will execute exe file with specific name | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Stordiag/)] |
| `Unregmp2.exe` | will execute exe file with specific name | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Unregmp2/)] |
| `Verclsid.exe` | will execute COM object from registry | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Verclsid/)] |
| `Wab.exe` | will execute dll from registry | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Wab/)] |
| `Winget.exe` | will execute yml | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Winget/)] |
| `Xwizard.exe` | execute command from registry | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Xwizard/)] |
| `Ieadvpack.dll` | .inf-file required to execute .sct-file (scriptlet using `scrobj.dll`) | [[open lolbas db](https://lolbas-project.github.io/lolbas/Libraries/Ieadvpack/)] |
| `Ieframe.dll` | .url-file required | [[open lolbas db](https://lolbas-project.github.io/lolbas/Libraries/Ieframe/)] |
| `Setupapi.dll` | .inf-file required to execute .sct-file (scriptlet using `scrobj.dll`) | [[open lolbas db](https://lolbas-project.github.io/lolbas/Libraries/Setupapi/)] |
| `Shdocvw.dll` | .url-file required | [[open lolbas db](https://lolbas-project.github.io/lolbas/Libraries/Shdocvw/)] |
| `Syssetup.dll` | .inf-file required to execute .sct-file (scriptlet using `scrobj.dll`) | [[open lolbas db](https://lolbas-project.github.io/lolbas/Libraries/Syssetup/)] |


### to be tested
- binaries:
    - Ftp.exe https://lolbas-project.github.io/lolbas/Binaries/Ftp/
    - Ieexec.exe https://lolbas-project.github.io/lolbas/Binaries/Ieexec/
    - Mavinject.exe https://lolbas-project.github.io/lolbas/Binaries/Mavinject/
    - Microsoft.Workflow.Compiler.exe https://lolbas-project.github.io/lolbas/Binaries/Microsoft.Workflow.Compiler/
    - Mmc.exe https://lolbas-project.github.io/lolbas/Binaries/Mmc/
    - Msbuild.exe https://lolbas-project.github.io/lolbas/Binaries/Msbuild/
    - Msdt.exe https://lolbas-project.github.io/lolbas/Binaries/Msdt/
    - Msedge.exe https://lolbas-project.github.io/lolbas/Binaries/Msedge/
    - Msiexec.exe https://lolbas-project.github.io/lolbas/Binaries/Msiexec/
    - Netsh.exe https://lolbas-project.github.io/lolbas/Binaries/Netsh/
    - Odbcconf.exe https://lolbas-project.github.io/lolbas/Binaries/Odbcconf/
    - Pculua.exe https://lolbas-project.github.io/lolbas/Binaries/Pcalua/
    - Pcwrun.exe https://lolbas-project.github.io/lolbas/Binaries/Pcwrun/
    - Presentationhost.exe https://lolbas-project.github.io/lolbas/Binaries/Presentationhost/
    - Rasautou.exe https://lolbas-project.github.io/lolbas/Binaries/Rasautou/
    - Regasm.exe https://lolbas-project.github.io/lolbas/Binaries/Regasm/
    - Register-cimprovider.exe https://lolbas-project.github.io/lolbas/Binaries/Register-cimprovider/
    - Regsvcs.exe https://lolbas-project.github.io/lolbas/Binaries/Regsvcs/
    - Runexehelper.exe https://lolbas-project.github.io/lolbas/Binaries/Runexehelper/
    - Runscripthelper.exe https://lolbas-project.github.io/lolbas/Binaries/Runscripthelper/
    - Scriptrunner.exe https://lolbas-project.github.io/lolbas/Binaries/Scriptrunner/
    - SettingSyncHost.exe https://lolbas-project.github.io/lolbas/Binaries/SettingSyncHost/
    - ssh.exe https://lolbas-project.github.io/lolbas/Binaries/Ssh/
    - SyncAppvPublishingServer.exe https://lolbas-project.github.io/lolbas/Binaries/Syncappvpublishingserver/
    - Ttdinject.exe https://lolbas-project.github.io/lolbas/Binaries/Ttdinject/
    - Tttracer.exe https://lolbas-project.github.io/lolbas/Binaries/Tttracer/
    - wbemtest.exe https://lolbas-project.github.io/lolbas/Binaries/Wbemtest/
    - Wlrmdr.exe https://lolbas-project.github.io/lolbas/Binaries/Wlrmdr/
    - Wmic.exe https://lolbas-project.github.io/lolbas/Binaries/Wmic/
    - WorkFolders.exe https://lolbas-project.github.io/lolbas/Binaries/WorkFolders/
    - Wuauclt.exe https://lolbas-project.github.io/lolbas/Binaries/Wuauclt/
    - msedge_proxy.exe https://lolbas-project.github.io/lolbas/Binaries/msedge_proxy/
    - msedgewebview2.exe https://lolbas-project.github.io/lolbas/Binaries/msedgewebview2/
    - wt.exe https://lolbas-project.github.io/lolbas/Binaries/wt/
- libraries:
    - Advpack.dll https://lolbas-project.github.io/lolbas/Libraries/Advpack/
    - Desk.cpl https://lolbas-project.github.io/lolbas/Libraries/Desk/
    - Mshtml.dll https://lolbas-project.github.io/lolbas/Libraries/Mshtml/
    - Pcwutl.dll https://lolbas-project.github.io/lolbas/Libraries/Pcwutl/
    - Shell32.dll https://lolbas-project.github.io/lolbas/Libraries/Shell32/
    - Url.dll https://lolbas-project.github.io/lolbas/Libraries/Url/
    - Zipfldr.dll https://lolbas-project.github.io/lolbas/Libraries/Zipfldr/

## YARA rules


## references
- LOtL database: https://github.com/LOLBAS-Project/LOLBAS
- system binary proxy execution: https://attack.mitre.org/techniques/T1218/
- social engineering toolkit: https://github.com/trustedsec/social-engineer-toolkit
- polyglot detector: https://github.com/Polydet/polydet
- polyglot databsse: https://github.com/Polydet/polyglot-database
- UAC bypass: https://github.com/hfiref0x/UACME
