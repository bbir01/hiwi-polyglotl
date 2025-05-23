# PolygLOtL / Living-off-the-Land Executions / installutil.exe
- `installutil.exe` can execute dotnet dll files
- the dll-file has to export the following function:
    ```cs
    [RunInstaller(true)]
    public class MyInstaller : Installer
    {
        public override void Uninstall(IDictionary savedState)
        {
            Process.Start("calc.exe");
        }
    }
    ```
