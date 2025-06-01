# PolygLOtL / Living-off-the-Land Executions / hh.exe
- Microsoft HTML Workshop required: https://learn.microsoft.com/en-us/previous-versions/windows/desktop/htmlhelp/microsoft-html-help-1-4-sdk is dead; instead use https://web.archive.org/web/20200918004813/http://download.microsoft.com/download/0/A/9/0A939EF6-E31C-430F-A3DF-DFAE7960D564/htmlhelp.exe
- build `.chm`-file using `hhc.exe .\poc.hhp`
- hh.exe is not considered, since
    - hh.exe warns the user abount ActiveX script execution
    - hh.exe is only capable of executing `*.chm` files; other file types will result in the file being "downloaded"
