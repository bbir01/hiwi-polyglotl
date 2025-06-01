import argparse
import ast
import enum
import json
import hashlib
import magic
import pathlib
import random

# enum class for supported lotl binary applications/libraries
class PolyLOtL(enum.Enum):
    advpack = "advpack"
    bash = "bash"
    cmd = "cmd"
    conhost = "conhost"
    control = "control"
    forfiles = "forfiles"
    installutil = "installutil"
    mavinject = "mavinject"
    msedge = "msedge"
    msedge_proxy = "msedge_proxy"
    msedgewebview2 = "msedgewebview2"
    mshta = "mshta"
    msiexec = "msiexec"
    odbcconf = "odbcconf"
    regasm = "regasm"
    registercimprovider = "registercimprovider"
    regsvcs = "regsvcs"
    regsvr32 = "regsvr32"
    rundll32 = "rundll32"
    schtasks = "schtasks"
    shell32 = "shell32"
    wt = "wt"

# enum class for general polyglot modes: prepending, appending, splitting
class PolyMod(enum.Enum):
    prep = "prep"
    appd = "appd"
    splt = "splt"

# initialize magic library
mime = magic.Magic(mime=True)

# load mapping of lotl execution to payload format
path_mapping: pathlib.Path = pathlib.Path("mappings.json").resolve()
assert path_mapping.exists()

with open(path_mapping, "r") as handle:
    mappings = json.load(handle)
    handle.close()
assert len(mappings) == len(PolyLOtL)

def help_text():
    return "\n\t" + "\n\t".join([f"./polyglotl.sh io/<file> {i['id'].split('.')[0]} {'' if len(i['mods']) == 1 and i['mods'][0] == 'prep' else '{' + ', '.join(i['mods']) + '}'}" for i in mappings])

parser = argparse.ArgumentParser(prog="./polyglotl.sh", description="generate harmless executable polyglot (audio) files", epilog=f"valid combinations: {help_text()}", formatter_class=argparse.RawTextHelpFormatter)

parser.add_argument("file")
parser.add_argument("lotl", choices=[e.value for e in PolyLOtL])
parser.add_argument("mod", choices=[e.value for e in PolyMod], default=[e.value for e in PolyMod][0], nargs="?")

args = parser.parse_args()

native_file: pathlib.Path = pathlib.Path(args.file).resolve()
polylotl: PolyLOtL = PolyLOtL[args.lotl]
polymod: PolyMod = PolyMod[args.mod]

# prepare native file

if not native_file.exists():
    raise FileNotFoundError(f"could not find file '{native_file}'")

with open(native_file, "rb") as handle:
    native_bytes: bytes = handle.read()
    native_mime = mime.from_file(native_file)
    handle.close()
assert len(native_bytes) > 0
print(f"native mime type is {native_mime}")

# prepare polyglot extension

def load_mapping_entry(polylotl: PolyLOtL) -> dict | None:
    for e in mappings:
        target = e["id"].split(".")[0]
        if target.lower() == polylotl.value.lower():
            return e
    return None

polyglot_target = load_mapping_entry(polylotl)
assert polyglot_target is not None
assert polymod.value in polyglot_target["mods"]

polyglot_data_obj: pathlib.Path = pathlib.Path(f"data/{polyglot_target['data']}").resolve()
assert polyglot_data_obj.exists()

polyglot_fragments = []
if polyglot_data_obj.suffix == ".bin":
    with open(polyglot_data_obj, "rb") as handle:
        print(f"reading polyglot from {polyglot_data_obj.name}")
        polyglot_fragments = [handle.read()]
        handle.close()
if polyglot_data_obj.suffix == ".json":
    with open(polyglot_data_obj, "r") as handle:
        print(f"reading polyglot from {polyglot_data_obj.name}")
        polyglot_fragments = [ast.literal_eval(x) for x in json.load(handle)]
        handle.close()

assert len(polyglot_fragments) > 0 and all([type(i) == bytes for i in polyglot_fragments])
print(f"loaded {len(polyglot_fragments)} polyglot fragment{'s' if len(polyglot_fragments) > 1 else ''}, {sum([len(i) for i in polyglot_fragments])} bytes in total")

# apply polyglot

poly_insertions: list = []
if polymod is PolyMod.prep:
    poly_insertions = [(0, b"".join(polyglot_fragments))]
if polymod is PolyMod.appd:
    poly_insertions = [(len(native_bytes), b"".join(polyglot_fragments))]
if polymod is PolyMod.splt:
    assert native_mime == "audio/mpeg" or native_mime == "audio/ogg"

    sync_word = b"\x00"
    if native_mime == "audio/mpeg":
        sync_word = b"\xff\xfb"
    if native_mime == "audio/ogg":
        sync_word = b"OggS"

    frame_offsets: list = []
    search_offset: int = 0
    while True: # get sync word positions of all frames
        next_frame: int = native_bytes.find(sync_word, search_offset)
        if next_frame == -1:
            break
        frame_offsets.append(next_frame)
        search_offset = next_frame + 1
    
    assert len(frame_offsets) - len(polyglot_fragments) - 1 > 0
    polyglot_start_frame: int = random.randint(0, len(frame_offsets) - len(polyglot_fragments) - 1)
    frame_offsets = frame_offsets[polyglot_start_frame:polyglot_start_frame + len(polyglot_fragments)]
    assert len(frame_offsets) == len(polyglot_fragments)

    poly_insertions = [(frame_offsets[i], polyglot_fragments[i]) for i in range(len(polyglot_fragments))]

processed_bytes: bytearray = bytearray(native_bytes[:])
processed_offset: int = 0
for insertion in poly_insertions:
    rip: int = processed_offset + insertion[0]
    processed_bytes[rip:rip] = insertion[1]

    processed_offset: int = processed_offset + len(insertion[1])
assert(len(processed_bytes) == len(native_bytes) + processed_offset)

# output

sha = hashlib.sha256()
sha.update(processed_bytes)
output_path: pathlib.Path = native_file.parent / f"{native_file.stem}_polygLOtL-{polylotl.value}-{polymod.value}-{str(sha.hexdigest())[0:8]}{native_file.suffix}"

with open(output_path, "wb") as handle:
    handle.write(processed_bytes)
    print(f"{len(processed_bytes)} bytes have been written to {output_path.name}")
    handle.close()
print("done")
