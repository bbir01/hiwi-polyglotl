# PolygLOtL / DLL (CPP)
- prepending of Dynamic Link Library (DLL) written in C++
- source code project [[here](./vs2022/cpp_dll/)]
- `advpack.dll` &rarr; `DllRegisterServer`
- `control.exe` &rarr; `CPlApplet`
- `mavinject.exe` &rarr; `DllMain`
- `msiexec.exe /y` &rarr; `DllRegisterServer`
- `msiexec.exe /z` &rarr; `DllUnregisterServer`
- `odbcconf.exe /a` &rarr; `DllRegisterServer` (does not work with `powershell.exe`, use `cmd.exe` or `Win+R` instead)
- `Register-CimProvider.exe -path` &rarr; `DllRegisterServer`
- `regsvr32.exe /s` &rarr; `DllRegisterServer`
- `regsvr32.exe /s /u` &rarr; `DllUnregisterServer`
- `regsvr32.exe /s /n /i` &rarr; `DllInstall`
- `rundll32.exe` &rarr; `PerformAction` (custom name)
- `shell32.dll` &rarr; `CPlApplet`
- implementation of `DllMain`
    ```cpp
    extern "C" __declspec(dllexport)
    BOOL WINAPI DllMain(HINSTANCE hinst, DWORD fdwReason, LPVOID lpReserved) {
        if (fdwReason == DLL_PROCESS_ATTACH)
            perform_action();
        return TRUE;
    }
    ```
- implementation of `CPlApplet`
    ```cpp
    extern "C" __declspec(dllexport)
    LONG CALLBACK CPlApplet(HWND hwndCpl, UINT uMsg, LPARAM lParam1, LPARAM lParam2) {
        if (uMsg == CPL_INIT)
            perform_action();
        return 0;
    }
    ```
- implementation of `DllInstall`
    ```cpp
    extern "C" __declspec(dllexport)
    HRESULT __stdcall DllInstall(BOOL bInstall, LPCWSTR cmdLine) {
        if(bInstall)
            perform_action();
        return S_OK;
    }
    ```
- implementation of `DllRegisterServer`
    ```cpp
    extern "C" __declspec(dllexport)
    HRESULT __stdcall DllRegisterServer(void) {
        perform_action();
        return S_OK;
    }
    ```
- implementation of `DllUnregisterServer`
    ```cpp
    extern "C" __declspec(dllexport)
    HRESULT __stdcall DllUnregisterServer(void) {
        perform_action();
        return S_OK;
    }
    ```
- implementation of `PerformAction` (name can be freely chosen)
    ```cpp
    extern "C" __declspec(dllexport)
    void CALLBACK PerformAction(HWND hwnd, HINSTANCE hinst, LPSTR lpszCmdLine, int nCmdShow) {
        perform_action();
    }
    ```
