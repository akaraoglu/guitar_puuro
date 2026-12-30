import mmap
import struct
import subprocess
from pathlib import Path
from sys import argv


RATE = 44100
SHDR = "<20sIIIIIBbHH"


def chunks(data, offset, end):
    while offset + 8 <= end:
        tag, size = struct.unpack_from("<4sI", data, offset)
        start = offset + 8
        yield tag, start, start + size
        offset = start + size + size % 2


def chunk(tag, payload):
    return tag + struct.pack("<I", len(payload)) + payload + bytes(len(payload) % 2)


def records(fmt, rows):
    return b"".join(struct.pack(fmt, *row) for row in rows)


def encode_sample(data, start, end, rate, right, treble_shelf):
    left_pcm = data[start * 2:end * 2]
    pcm = bytearray(left_pcm)
    if right is not None:
        right_pcm = data[right * 2:(right + end - start) * 2]
        values = zip(struct.iter_unpack("<h", left_pcm), struct.iter_unpack("<h", right_pcm))
        pcm = records("<h", (((l[0] + r[0]) // 2,) for l, r in values))
    args = ["ffmpeg", "-v", "error", "-f", "s16le", "-ar", str(rate), "-ac", "1", "-i", "pipe:0"]
    if treble_shelf is not None:
        frequency, gain = treble_shelf
        duration = (end - start) / rate
        args += ["-af", f"treble=f={frequency}:g={gain}:w=0.707,afade=t=out:st={max(0, duration - .2)}:d=0.2"]
    args += ["-ar", str(RATE), "-c:a", "libvorbis", "-q:a", "4", "-fflags", "+bitexact", "-f", "ogg", "pipe:1"]
    return subprocess.run(args, input=pcm, stdout=subprocess.PIPE, check=True).stdout


def read_samples(path, treble_shelf):
    with path.open("rb") as file, mmap.mmap(file.fileno(), 0, access=mmap.ACCESS_READ) as data:
        lists = {data[a:a+4]: (a+4, b) for tag, a, b in chunks(data, 12, len(data)) if tag == b"LIST"}
        sample_start, sample_end = next((a, b) for tag, a, b in chunks(data, *lists[b"sdta"]) if tag == b"smpl")
        first, last = next((a, b) for tag, a, b in chunks(data, *lists[b"pdta"]) if tag == b"shdr")
        headers = list(struct.iter_unpack(SHDR, data[first:last]))[:-1]
        samples = memoryview(data)[sample_start:sample_end]
        try:
            for name, start, end, loop_start, loop_end, rate, pitch, cents, link, kind in headers:
                name = name.rstrip(b"\0")
                if treble_shelf is not None:
                    if kind != 4 or not name.endswith(b"_01_L"):
                        continue
                    end = min(end, start + 8 * rate)
                    right = headers[link][1]
                    layer = b"_soft_" not in name
                    loop = (0, round((end - start) * RATE / rate))
                else:
                    assert kind == 1 and rate == RATE
                    right = None
                    layer = 0
                    loop = (loop_start - start, loop_end - start)
                encoded = encode_sample(samples, start, end, rate, right, treble_shelf)
                yield pitch, cents, layer, name, loop, encoded
        finally:
            samples.release()


def build(clean, overdrive, distorted, finger_bass, picked_bass):
    presets, pbag, pgen = [], [], []
    instruments, ibag, igen, samples = [], [], [], []
    ogg = bytearray()
    patches = [
        (27, b"Puuro Clean Guitar", clean, -1050, 45, None),
        (29, b"Puuro Overdrive", overdrive, -1400, 30, (3800, -3)),
        (30, b"Puuro Distortion", distorted, -1400, 45, (3500, -4.5)),
        (33, b"Puuro Finger Bass", finger_bass, -1200, 35, None),
        (34, b"Puuro Picked Bass", picked_bass, -2084, 35, None),
    ]
    for program, name, path, release, attenuation, treble_shelf in patches:
        presets.append((name, program, 0, len(pbag), 0, 0, 0))
        pbag.append((len(pgen), 0))
        pgen.append((41, len(instruments)))
        instruments.append((name, len(ibag)))
        ibag.append((len(igen), 0))
        igen += [(38, release), (48, attenuation)]
        path_samples = list(read_samples(path, treble_shelf))
        for layer in sorted({row[2] for row in path_samples}):
            zones = sorted(row for row in path_samples if row[2] == layer)
            low = 0
            for index, (pitch, cents, _, label, (loop_start, loop_end), encoded) in enumerate(zones):
                high = (pitch + zones[index+1][0]) // 2 if index + 1 < len(zones) else 127
                ibag.append((len(igen), 0))
                igen.append((43, low | high << 8))
                if treble_shelf is not None:
                    igen.append((44, (86 | 127 << 8) if layer else (85 << 8)))
                elif program == 27 and pitch <= 71:
                    igen.append((54, 1))
                igen.append((53, len(samples)))
                offset = len(ogg)
                ogg.extend(encoded)
                samples.append((label, offset, len(ogg), loop_start, loop_end, RATE, pitch, cents, 0, 17))
                low = high + 1
    presets.append((b"EOP", 0, 0, len(pbag), 0, 0, 0))
    instruments.append((b"EOI", len(ibag)))
    pbag.append((len(pgen), 0))
    ibag.append((len(igen), 0))
    samples.append((b"EOS", 0, 0, 0, 0, 0, 0, 0, 0, 0))
    hydra = [
        (b"phdr", "<20sHHHIII", presets), (b"pbag", "<HH", pbag),
        (b"pmod", "<10s", [(b"",)]), (b"pgen", "<Hh", pgen + [(0, 0)]),
        (b"inst", "<20sH", instruments), (b"ibag", "<HH", ibag),
        (b"imod", "<10s", [(b"",)]), (b"igen", "<Hh", igen + [(0, 0)]),
        (b"shdr", SHDR, samples),
    ]
    info = chunk(b"ifil", struct.pack("<HH", 3, 1)) + chunk(b"INAM", b"Puuro Guitars\0\0\0")
    ogg.extend(bytes(len(ogg) % 2))
    return chunk(b"RIFF", b"sfbk"
                 + chunk(b"LIST", b"INFO" + info)
                 + chunk(b"LIST", b"sdta" + chunk(b"smpl", ogg))
                 + chunk(b"LIST", b"pdta" + b"".join(chunk(tag, records(fmt, rows)) for tag, fmt, rows in hydra)))


if __name__ == "__main__":
    *source_paths, output_path = map(Path, argv[1:])
    bank = build(*source_paths)
    if len(bank) > 8 * 2**20:
        raise ValueError(f"Guitar bank is {len(bank)} bytes, above the 8 MiB budget.")
    output_path.write_bytes(bank)
