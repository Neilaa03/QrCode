# Simplified QR Code

A simple Python project to:
- generate a custom QR-like image from text/URL
- decode that image back to text

## Requirements

- Python 3.9+
- `numpy`
- `opencv-python`

## Installation

```bash
python3 -m pip install numpy opencv-python
```

## Project Files

- `encode.py`: encoder script (text -> QR image)
- `decode.py`: decoder script (QR image -> text)
- `shared_settings.py`: shared minimal logic (bit format, size selection, reserved zones, mask)

## How To Run

1. 
```bash
python3 encode.py
```
Optional : you can change input text url to encode

2. 
```bash
python3 decode.py
```