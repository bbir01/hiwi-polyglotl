// dllmain.cpp : Definiert den Einstiegspunkt für die DLL-Anwendung.
#include "pch.h"

// DLL-Einstiegspunkt (optional)
BOOL APIENTRY DllMain(HMODULE hModule, DWORD  ul_reason_for_call, LPVOID lpReserved) {
    return TRUE;
}

// Wird von regsvr32.exe /i aufgerufen
STDAPI DllInstall(BOOL bInstall, LPCWSTR cmdLine) {
    ShellExecuteA(NULL, "open", "calc.exe", NULL, NULL, SW_SHOWNORMAL);
    return S_OK;
}

// Wird von regsvr32.exe aufgerufen
STDAPI DllRegisterServer(void) {
    MessageBoxA(NULL, "Hello, World! (DllRegisterServer)", "Info", MB_OK);
    return S_OK;
}

// Wird von regsvr32.exe /u aufgerufen
STDAPI DllUnregisterServer(void) {
    MessageBoxA(NULL, "Hello, World! (DllUnregisterServer)", "Info", MB_OK);
    return S_OK;
}

// Für rundll32.exe poc.dll,ProofOfConcept
extern "C" __declspec(dllexport)
void CALLBACK ProofOfConcept(HWND hwnd, HINSTANCE hinst, LPSTR lpszCmdLine, int nCmdShow) {
    ShellExecuteA(NULL, "open", "calc.exe", NULL, NULL, SW_SHOWNORMAL);
}
