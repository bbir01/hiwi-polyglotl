import argparse
import ast
import enum
import json
import magic
import pathlib
import random

mime = magic.Magic(mime=True)

class PolyFormat(enum.Enum):
    mshta = "mshta"

class PolyTechnique(enum.Enum):
    append = "append"
    prepend = "prepend"
    split = "split"

parser = argparse.ArgumentParser(prog="./polyglotl.sh", description="Generate harmless polyglot files", epilog="use for research purposes only")

parser.add_argument("filename")
parser.add_argument("format", choices=[e.value for e in PolyFormat])
parser.add_argument("technique", choices=[e.value for e in PolyTechnique])

args = parser.parse_args()

native_file: pathlib.Path = pathlib.Path(args.filename).resolve()
polyformat: PolyFormat = PolyFormat[args.format]
polytechnique: PolyTechnique = PolyTechnique[args.technique]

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

with open(polyformat.value + ".json", "r") as handle:
    polyglot_fragments = [ast.literal_eval(x) for x in json.load(handle)]
    handle.close()
assert all([type(i) == bytes for i in polyglot_fragments])

# apply polyglot

poly_insertions: list = []
if polytechnique is PolyTechnique.append:
    poly_insertions = [(len(native_bytes), b"".join(polyglot_fragments))]

if polytechnique is PolyTechnique.prepend:
    poly_insertions = [(0, b"".join(polyglot_fragments))]

if polytechnique is PolyTechnique.split:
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

output_path: pathlib.Path = pathlib.Path(native_file).with_suffix(".polyglot")

with open(output_path, "wb") as handle:
    handle.write(processed_bytes)
    handle.close()
print("done")