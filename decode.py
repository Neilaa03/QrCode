import cv2
import numpy as np

from shared_settings import (
    QUIET_ZONE,
    SCALE,
    THRESHOLD,
    bits_to_text,
    data_positions,
    extract_payload_bits,
    mask_condition,
)


def load_matrix(filename, scale=SCALE, quiet_zone=QUIET_ZONE, threshold=THRESHOLD):
    arr = cv2.imread(filename, cv2.IMREAD_GRAYSCALE)
    if arr is None:
        raise ValueError(f"Could not read image: {filename}")

    binary = (arr < threshold).astype(np.uint8)

    if binary.shape[0] != binary.shape[1] or binary.shape[0] % scale != 0:
        raise ValueError("Image size is not compatible with SCALE")

    modules = binary.shape[0] // scale
    small = np.zeros((modules, modules), dtype=np.uint8)

    for i in range(modules):
        for j in range(modules):
            block = binary[i * scale:(i + 1) * scale, j * scale:(j + 1) * scale]
            small[i][j] = 1 if np.mean(block) >= 0.5 else 0

    return small[quiet_zone:modules - quiet_zone, quiet_zone:modules - quiet_zone]


def decode_matrix(matrix):
    n = len(matrix)
    positions = data_positions(n)

    bits = []
    for i, j in positions:
        value = int(matrix[i][j])
        if mask_condition(i, j):
            value ^= 1
        bits.append(str(value))

    stream = "".join(bits)
    payload_bits = extract_payload_bits(stream)
    return bits_to_text(payload_bits)


def main():
    input_file = "qr.png"

    matrix = load_matrix(input_file)
    text = decode_matrix(matrix)
    print(text)


if __name__ == "__main__":
    main()
