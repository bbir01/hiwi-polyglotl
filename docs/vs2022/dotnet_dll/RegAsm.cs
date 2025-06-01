using System;
using System.Diagnostics;
using System.Runtime.InteropServices;

// benötigt "starken Namen" (Signatur)

[ComVisible(true)]
[Guid("AB12CD34-5678-90EF-ABCD-1234567890AB")]
[ClassInterface(ClassInterfaceType.None)]
public class RegAsm
{
    // C:\Windows\Microsoft.NET\Framework64\v4.0.30319\RegAsm.exe /u .\dotnet_dll.dll
    [ComUnregisterFunction]
    public static void UnregisterClass(string key)
    {
        Process.Start("calc.exe");
    }
}
