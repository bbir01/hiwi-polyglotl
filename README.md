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
| `Mavinject.exe <PID> /INJECTRUNNING /U <file>.[mp3/ogg]` | [[PoD](./docs/polyglots/pod.md)] | [[example](./io/)] | `./polyglotl.sh <file>.[mp3/ogg] mavinject prepend` | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Mavinject/)] [[view details](./docs/mavinject.exe.md)] |
| `"C:\Program Files (x86)\Microsoft\Edge\Application\msedge[_proxy].exe" --disable-gpu-sandbox --gpu-launcher="<file>.[mp3/ogg]"` | [[PoE](./docs/polyglots/poe.md)] | [[example](./io/)] | `./polyglotl.sh <file>.[mp3/ogg] msedge prepend` | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/msedge_proxy/)] [[view details](./docs/msedge.exe.md)] |
| `"C:\Program Files (x86)\Microsoft\Edge\Application\136.0.3240.92\msedge.exe" --disable-gpu-sandbox --gpu-launcher="<file>.[mp3/ogg]"` | [[PoE](./docs/polyglots/poe.md)] | [[example](./io/)] | `./polyglotl.sh <file>.[mp3/ogg] msedge prepend` | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Msedge/)] [[view details](./docs/msedge.exe.md)] |
| `"C:\Program Files (x86)\Microsoft\Edge\Application\136.0.3240.92\msedgewebview2.exe" --no-sandbox --browser-subprocess-path="<file>.[mp3/ogg]"` | [[PoE](./docs/polyglots/poe.md)] | [[example](./io/)] | `./polyglotl.sh <file>.[mp3/ogg] msedge prepend` | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/msedgewebview2/)] [[view details](./docs/msedge.exe.md)] |
| `Mshta.exe <file>.[mp3/ogg]` | [[IoHTA](./docs/polyglots/iohta.md)] | [[example](./io/)] | `./polyglotl.sh <file>.[mp3/ogg] mshta [prepend/append/split]` | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Mshta/)] [[view details](./docs/mshta.exe.md)] [[T1218.005](https://attack.mitre.org/techniques/T1218/005/)] |
| `Regsvr32.exe /s /n /i <file>.[mp3/ogg]` | [[PoD](./docs/polyglots/pod.md)] | [[example](./io/)] | `./polyglotl.sh <file>.[mp3/ogg] regsvr32 prepend` | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Regsvr32/)] [[view details](./docs/regsvr32.exe.md)] |
| `Rundll32.exe <file>.[mp3/ogg],DllInstall` | [[PoD](./docs/polyglots/pod.md)] | [[example](./io/)] | `./polyglotl.sh <file>.[mp3/ogg] rundll32 prepend` | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Rundll32/)] [[view details](./docs/rundll32.exe.md)] |
| `Wmic.exe process call create "<file>.[mp3/ogg]"` | [[PoE](./docs/polyglots/poe.md)] | [[example](./io/)] | `./polyglotl.sh <file>.[mp3/ogg] wmic prepend` | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Wmic/)] [[view details](./docs/wmic.exe.md)] |
| `Wt.exe <file>.[mp3/ogg]` | [[PoE](./docs/polyglots/poe.md)] | [[example](./io/)] | `./polyglotl.sh <file>.[mp3/ogg] wt prepend` | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/wt/)] [[view details](./docs/wt.exe.md)] |
| `rundll32.exe shell32.dll,Control_RunDLL <file>.[mp3/ogg]` | [[PoE](./docs/polyglots/pod.md)] | [[example](./io/)] | `./polyglotl.sh <file>.[mp3/ogg] shell32 prepend` | [[open lolbas db](https://lolbas-project.github.io/lolbas/Libraries/Shell32/)] [[view details](./docs/shell32.dll.md)] |

### not applicable
- not considered because:
    - N_A_WIN11: application is not available on Windows 11 anymore
    - N_A_WINSVR: application is only available on Windows Server
- practical problems when using polyglot files for LOL executions:
    - N_A_ADMIN: administrator privileges required
    - N_A_GUI_INTERACTION: (too many) GUI interaction required
    - N_A_INF_SCROBJ_DLL: a `.inf`-file is used to launch a scriptlet `.sct`-file using `scrobj.dll` (multi file setup required)
    - N_A_MULTIPLE_STEPS: execution requires multiple/too many steps
    - N_A_PLAY_AUDIO: execution will start playback of the polyglot `.mp3`-file instead of executing the datastream
    - N_A_REGISTRY: execution requires a specific registry key setup
    - N_A_SPECIFIC_PATH: execution requires a specific file to be placed in a specific location and/or with a specific name

| executable | not possible using audio files | reference |
| --- | --- | --- |
| `AddinUtil.exe` | [N_A_SPECIFIC_PATH] | [[view details](https://lolbas-project.github.io/lolbas/Binaries/Addinutil/)] |
| `At.exe` | [N_A_WIN11] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/At/)] |
| `Atbroker.exe` | [N_A_REGISTRY] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Atbroker/)] |
| `Bitsadmin.exe` | [N_A_WIN11] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Bitsadmin/)] |
| `CertOC.exe ` | [N_A_WINSVR] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Certoc/)] |
| `Cmstp.exe ` | [N_A_INF_SCROBJ_DLL] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Cmstp/)] |
| `CustomShellHost.exe` | [N_A_SPECIFIC_PATH] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/CustomShellHost/)] |
| `Diantz.exe` | [N_A_WINSVR] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Diantz/)] |
| `Diskshadow.exe` | [N_A_WINSVR] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Diskshadow/)] |
| `Dnscmd.exe` | [N_A_WINSVR] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Dnscmd/)] |
| `Explorer.exe` | [N_A_PLAY_AUDIO] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Explorer/)] |
| `Extexport.exe` | [N_A_SPECIFIC_PATH] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Extexport/)] |
| `Fsutil.exe` | [N_A_SPECIFIC_PATH] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Fsutil/)] |
| `Ftp.exe` | [N_A_MULTIPLE_STEPS] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Ftp/)] |
| `Gpscript.exe` | [N_A_REGISTRY] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Gpscript/)] |
| `Hh.exe` | [[view details](./docs/XXX_hh.exe.md)] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Hh/)] [[T1218.001](https://attack.mitre.org/techniques/T1218/001/)] |
| `Ie4uinit.exe` | [N_A_SPECIFIC_PATH] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Ie4uinit/)] |
| `iediagcmd.exe` | [N_A_SPECIFIC_PATH] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Iediagcmd/)] |
| `Ieexec.exe` | [N_A_WIN11] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Ieexec/)] |
| `Infdefaultinstall.exe` | [N_A_INF_SCROBJ_DLL] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Infdefaultinstall/)] |
| `Makecab.exe` | .ddf-file required | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Makecab/)] |
| `Microsoft.Workflow.Compiler.exe` | [N_A_SPECIFIC_PATH] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Microsoft.Workflow.Compiler/)] |
| `Msconfig.exe` | [N_A_SPECIFIC_PATH] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Msconfig/)] |
| `Msbuild.exe` | [N_A_SPECIFIC_PATH] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Msbuild/)] |
| `Msdt.exe` | [N_A_SPECIFIC_PATH] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Msdt/)] |
| `Mmc.exe` | [N_A_REGISTRY] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Mmc/)] |
| `Netsh.exe` | [N_A_ADMIN] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Netsh/)] |
| `OfflineScannerShell.exe` | [N_A_SPECIFIC_PATH] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/OfflineScannerShell/)] |
| `Pculua.exe` | [N_A_PLAY_AUDIO] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Pcalua/)] |
| `Pcwrun.exe` | does not work with mp3 extension | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Pcwrun/)] |
| `Pnputil.exe` | will execute inf file | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Pnputil/)] |
| `Presentationhost.exe ` | [N_A_WIN11] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Presentationhost/)] |
| `Provlaunch.exe` | [N_A_REGISTRY] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Provlaunch/)] |
| `Rasautou.exe` | [N_A_WIN11] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Rasautou/)] |
| `Register-cimprovider.exe` | mp3 file not applicable as wmi provider | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Register-cimprovider/)] |
| `Runexehelper.exe` | not reproducable | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Runexehelper/)] |
| `Runonce.exe` | [N_A_REGISTRY] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Runonce/)] |
| `Runscripthelper.exe` | executes powershell | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Runscripthelper/)] |
| `Schtasks.exe` | task scheduler | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Schtasks/)] |
| `Scriptrunner.exe` | [N_A_PLAY_AUDIO] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Scriptrunner/)] |
| `Setres.exe` | [N_A_SPECIFIC_PATH] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Setres/)] |
| `SettingSyncHost.exe` | [N_A_WIN11] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/SettingSyncHost/)] |
| `ssh.exe` | advanced key setup required | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Ssh/)] |
| `Stordiag.exe` | [N_A_SPECIFIC_PATH] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Stordiag/)] |
| `SyncAppvPublishingServer.exe` | [N_A_WIN11] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Syncappvpublishingserver/)] |
| `Ttdinject.exe` | [N_A_ADMIN] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Ttdinject/)] |
| `Tttracer.exe` | [N_A_ADMIN] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Tttracer/)] |
| `Unregmp2.exe` | [N_A_SPECIFIC_PATH] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Unregmp2/)] |
| `Verclsid.exe` | [N_A_REGISTRY] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Verclsid/)] |
| `Wab.exe` | will execute dll from registry | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Wab/)] |
| `Wbemtest.exe` | [N_A_GUI_INTERACTION] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Wbemtest/)] |
| `Winget.exe` | will execute yml | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Winget/)] |
| `Wlrmdr.exe` | [N_A_PLAY_AUDIO] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Wlrmdr/)] |
| `WorkFolders.exe` | [N_A_SPECIFIC_PATH] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/WorkFolders/)] |
| `Wuauclt.exe` | [N_A_WIN11] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Wuauclt/)] |
| `Xwizard.exe` | [N_A_REGISTRY] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Binaries/Xwizard/)] |
| `Desk.cpl` | [N_A_SPECIFIC_PATH] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Libraries/Desk/)] |
| `Ieadvpack.dll` | [N_A_INF_SCROBJ_DLL] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Libraries/Ieadvpack/)] |
| `Ieframe.dll` | .url-file required | [[open lolbas db](https://lolbas-project.github.io/lolbas/Libraries/Ieframe/)] |
| `Pcwutl.dll` | [N_A_PLAY_AUDIO] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Libraries/Pcwutl/)] |
| `Setupapi.dll` | [N_A_INF_SCROBJ_DLL] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Libraries/Setupapi/)] |
| `Shdocvw.dll` | .url-file required | [[open lolbas db](https://lolbas-project.github.io/lolbas/Libraries/Shdocvw/)] |
| `Syssetup.dll` | [N_A_INF_SCROBJ_DLL] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Libraries/Syssetup/)] |
| `Url.dll` | [N_A_PLAY_AUDIO] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Libraries/Url/)] |
| `Zipfldr.dll` | [N_A_PLAY_AUDIO] | [[open lolbas db](https://lolbas-project.github.io/lolbas/Libraries/Zipfldr/)] |

### to be tested
- Wurm drin:
    - Regasm.exe https://lolbas-project.github.io/lolbas/Binaries/Regasm/ .NET-DLL Funktionen COM-export
    - Regsvcs.exe https://lolbas-project.github.io/lolbas/Binaries/Regsvcs/ DLL muss vmtl signiert sein ("starker Name")
    - TODO Advpack.dll https://lolbas-project.github.io/lolbas/Libraries/Advpack/ cpp DLL: RegisterOCX function
    - TODO Mshtml.dll https://lolbas-project.github.io/lolbas/Libraries/Mshtml/
    - Msiexec.exe https://lolbas-project.github.io/lolbas/Binaries/Msiexec/
    - | `Odbcconf.exe` |  | [[open lolbas db](https://lolbas-project.githubio/lolbas/Binaries/Odbcconf/)] |

## YARA rules


## references
- LOtL database: https://github.com/LOLBAS-Project/LOLBAS
- system binary proxy execution: https://attack.mitre.org/techniques/T1218/
- social engineering toolkit: https://github.com/trustedsec/social-engineer-toolkit
- polyglot detector: https://github.com/Polydet/polydet
- polyglot databsse: https://github.com/Polydet/polyglot-database
- UAC bypass: https://github.com/hfiref0x/UACME
