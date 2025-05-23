using System;
using System.Collections;
using System.ComponentModel;
using System.Configuration.Install;
using System.Diagnostics;

[RunInstaller(true)]
public class MyInstaller : Installer
{
    // Wird bei InstallUtil /U aufgerufen
    public override void Uninstall(IDictionary savedState)
    {
        Process.Start("calc.exe");
    }
}