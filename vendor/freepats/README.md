# Puuro Guitars

This bank adapts recordings from FreePats under [CC0 1.0 Universal](CC0-1.0.txt). The upstream archives contain the original license and source notes.

| Source archive | SHA-256 |
| --- | --- |
| [FSBS clean bridge small SF2, 2026-08-07](https://github.com/freepats/electric-guitar-FSBS-clean/releases/download/2026-08-07/EGuitarFSBS-clean-bridge-small-SF2-20260807.7z) | `bcea7d4c92a1cc6a26e545a218b34e59037d4bab6cf0fce24396428e6934d69c` |
| [FSBS dist2 bridge SF2, 2022-09-11](https://github.com/freepats/electric-guitar-FSBS-dist2/releases/download/2022-09-11/EGuitarFSBS-dist2-SF2-20220911.7z) | `0ed99135d955940c1200e09ca9e36e261dfebbe8767ae58da6f298fe29fdd146` |
| [FSBS dist1 bridge SF2, 2022-09-11](https://github.com/freepats/electric-guitar-FSBS-dist1/releases/download/2022-09-11/EGuitarFSBS-dist1-SF2-20220911.7z) | `4f0859f02c3c001059b73c98f9300bbf34c6490e6b235d60c8356291a38313d0` |
| [Finger Bass YR SF2, 2019-09-30](https://github.com/freepats/electric-bass-YR/releases/download/2019-09-30/FingerBassYR-SF2-20190930.7z) | `f5b5cfe04435a9e9037d1f97d515dc596535acf26637db9579d724cd757f179e` |
| [Picked Bass YR SF2, 2019-09-30](https://github.com/freepats/electric-bass-YR/releases/download/2019-09-30/PickedBassYR-SF2-20190930.7z) | `e6bff767c352cd27de2de8cfff326d0849a76bb38d876075eecd5ffd2dc5afd0` |

To regenerate the bank, extract the SF2 files and run the following command with Python 3 and FFmpeg with libvorbis available.

```sh
python3 vendor/freepats/make-bank.py clean.sf2 dist2.sf2 dist1.sf2 finger-bass.sf2 picked-bass.sf2 vendor/freepats/Puuro_Guitars.sf3
```

The bank maps the recordings to GM programs 27 (clean guitar), 29 (overdrive), 30 (distortion), 33 (fingered bass), and 34 (picked bass), using zero-based program numbers. It preserves the clean guitar loops and reduces the driven guitar recordings to mono with up to two pick intensities per root note and eight seconds per sample. The driven samples get a treble cut before encoding to reduce fizz. The clean, overdrive, and distortion preset levels are matched using the same reference riff. The player loads the bank after MuseScore General Lite, which supplies the remaining instruments. Building the offline HTML from the checked-in bank uses only Python's standard library.
