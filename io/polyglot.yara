import "console"
import "pe"

// assumptions:
//
// pe.checksum
//      0 for cpp dll files
//      x for dotnet dll files
//      x for executable files
//
// pe.number_of_exports
//      x for cpp dll files
//      0 for dotnet dll files
//      0 for executable files

rule is_dll {
    condition:
        pe.is_dll() and pe.characteristics & pe.DLL
}

rule is_hta {
    strings:
        $htaheader = "HTA:APPLICATION"
    condition:
        any of them
}

rule is_exe {
    condition:
        pe.is_pe and pe.characteristics & pe.EXECUTABLE_IMAGE and not is_dll
}

rule is_dll_cpp {
    condition:
        is_dll and pe.checksum == 0 and pe.number_of_exports > 0 and pe.data_directories[14].size == 0
}

rule is_dll_dotnet {
    condition:
        is_dll and pe.checksum > 0 and pe.number_of_exports == 0 and pe.data_directories[14].size > 0
}

// fires whenever cpp dll contains suspicious exports
rule is_dll_cpp_sus {
    condition:
        is_dll_cpp and (pe.exports("DllMain") or pe.exports("DllRegisterServer") or pe.exports("DllUnregisterServer") or pe.exports("DllInstall") or pe.exports("CPlApplet"))
}

// fires whenever dotnet dll checksum fails
rule is_dll_dotnet_sus {
    condition:
        is_dll_dotnet and pe.checksum != pe.calculate_checksum()
}

rule is_polyglot : main {
    strings:
        $mpeg_sync_word = { FF (F? | E?) }
        $oggv_page_word = "OggS"
    condition:
        (is_exe or is_hta or is_dll_cpp_sus or is_dll_dotnet_sus) and (#mpeg_sync_word > 100 or #oggv_page_word > 0)
}
