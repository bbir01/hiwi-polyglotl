using System.ComponentModel;
using System.Configuration.Install;
using System.Diagnostics;

[RunInstaller(true)]
public class InstallUtil : Installer
{
    // C:\Windows\Microsoft.NET\Framework64\v4.0.30319\InstallUtil.exe .\dotnet_dll.dll
    public override void Install(System.Collections.IDictionary stateSaver)
    {
        Process.Start("calc.exe");
    }

    // C:\Windows\Microsoft.NET\Framework64\v4.0.30319\InstallUtil.exe /U .\dotnet_dll.dll
    public override void Uninstall(System.Collections.IDictionary savedState)
    {
        Process.Start("calc.exe");
    }
}
