// dllmain.cpp : Definiert den Einstiegspunkt für die DLL-Anwendung.
#include "pch.h"

void msg_box() {
    MessageBoxA(NULL, "Hello, World!", "Info", MB_OK);
}

void exec_calc() {
    ShellExecuteA(NULL, "open", "calc.exe", NULL, NULL, SW_SHOWNORMAL);
}

// DLL-Einstiegspunkt
BOOL APIENTRY DllMain(HMODULE hModule, DWORD  ul_reason_for_call, LPVOID lpReserved) {
    if (ul_reason_for_call == DLL_PROCESS_ATTACH)
        exec_calc();
    return TRUE;
}

// DLL-Einstiegspunkt für DLL-Injections (optional)
BOOL WINAPI DllMain(HINSTANCE hinstDLL, DWORD  fdwReason, LPVOID lpReserved) {
    if (fdwReason == DLL_PROCESS_ATTACH)
        exec_calc();
    return TRUE;
}

// Wird von regsvr32.exe /i aufgerufen
STDAPI DllInstall(BOOL bInstall, LPCWSTR cmdLine) {
    exec_calc();
    return S_OK;
}

// Wird von regsvr32.exe aufgerufen
STDAPI DllRegisterServer(void) {
    exec_calc();
    return S_OK;
}

// Wird von regsvr32.exe /u aufgerufen
STDAPI DllUnregisterServer(void) {
    exec_calc();
    return S_OK;
}

// Für control.exe Pfad\zur\datei.cpl
extern "C" __declspec(dllexport)
LONG CALLBACK CPlApplet(HWND hwndCpl, UINT uMsg, LPARAM lParam1, LPARAM lParam2) {
    if (uMsg == CPL_INIT)
        exec_calc();
    return 0;
}
