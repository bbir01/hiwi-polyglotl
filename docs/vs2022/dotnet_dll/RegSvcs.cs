using System;
using System.Diagnostics;
using System.EnterpriseServices;
using System.Runtime.InteropServices;

// benötigt "starken Namen" (Signatur)

[ComVisible(true)]
[Guid("12345678-ABCD-1234-DCBA-87654321ABCD")]
[ClassInterface(ClassInterfaceType.None)]
public class RegSvcs : ServicedComponent
{
    // C:\Windows\Microsoft.NET\Framework64\v4.0.30319\RegSvcs.exe .\dotnet_dll.dll
    public RegSvcs()
    {
        Process.Start("calc.exe");
    }
}
