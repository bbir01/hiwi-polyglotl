# PolygLOtL / Living-off-the-Land Executions / control.exe
- `control.exe` can execute dll and cpl files
- the dll/cpl-file has to export the following function:
    ```cpp
    extern "C" __declspec(dllexport)
    LONG CALLBACK CPlApplet(HWND hwndCpl, UINT uMsg, LPARAM lParam1, LPARAM lParam2) {
        if (uMsg == CPL_INIT)
            ShellExecuteA(NULL, "open", "calc.exe", NULL, NULL, SW_SHOWNORMAL);
        return 0;
    }
    ```
