import "console"
import "math"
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

// egligible for polyglot executions
rule is_dll {
    condition:
        pe.is_dll() and pe.characteristics & pe.DLL
}
rule is_exe {
    condition:
        pe.is_pe and pe.characteristics & pe.EXECUTABLE_IMAGE and not is_dll
}
rule is_hta {
    strings:
        $htaheader = "HTA:APPLICATION"
    condition:
        #htaheader > 0
}
rule is_script {
    strings:
        $jstag = { 3C 73 63 72 69 70 74 [-] 3C 2F 73 63 72 69 70 74 3E }
    condition:
        #jstag > 0
}

// common covert formats
rule is_mp3 {
    strings:
        $mpeg_sync_word = { FF (F? | E?) }
        $id3 = "ID3"
    condition:
        @id3[0] == 0 or #mpeg_sync_word > 99
}
rule is_ogg {
    strings:
        $oggv_page_word = "OggS"
    condition:
        #oggv_page_word > 0
}
rule is_svg {
    strings:
        $xmlheader = "<?xml" ascii
        $xmlns = "http://www.w3.org/2000/svg" ascii
        $svgheader = "<svg" ascii
    condition:
        (#xmlheader > 0 or #xmlns > 0) and #svgheader > 0
}
rule is_wav {
    strings:
        $wavheader = { 52 49 46 46 ?? ?? ?? ?? 57 41 56 45 }
    condition:
        any of them
}
rule is_flac {
    strings:
        $flacheader = { 66 4C 61 43 }
    condition:
        any of them
}

// distinguish dll type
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
    condition: // (execution) and (covert format)
        (is_exe or is_hta or is_script or is_dll_cpp_sus or is_dll_dotnet_sus) and (is_mp3 or is_ogg or is_svg or is_wav or is_flac)
}

// https://gitlab.gnome.org/GNOME/gimp/-/issues/12790
rule is_xwd {
    strings:
        $xwdheader = { 00 00 00 07 }
    condition:
        @xwdheader == 4 and uint32be(0) >= 100
}
rule cve20252760a : main {
    condition: // width * height * bits_per_pixel >= 1024 * 1024 * 1024
        is_xwd and (uint32be(16) * uint32be(20) * uint32be(44) >= 0x40000000 or filesize > 0x40000000)
}

// https://gitlab.gnome.org/GNOME/gimp/-/issues/12790
rule is_dds {
    strings:
        $ddsheader = { 44 44 53 20 }
    condition:
        @ddsheader == 0 and uint32(4) >= 124
}
rule cve20252760b : main {
    condition: // width * height * bits_per_pixel >= 1024 * 1024 * 1024
        is_dds and (uint32(12) * uint32(16) * math.max(8, uint32(88)) >= 0x40000000 or filesize > 0x40000000)
}

// https://gitlab.gnome.org/GNOME/gimp/-/issues/13073
rule is_fli {
    strings:
        $flicheader = { (11 | 12) AF }
    condition:
        @flicheader == 4
}
rule cve20252761 : main {
    condition:
        is_fli and (uint32(0) != filesize) and console.log("frames: ", uint16(6)) and console.log("width: ", uint16(8)) and console.log("height: ", uint16(10)) and console.log("depth: ", uint16(12))
}
