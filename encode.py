import cv2
import numpy as np

from shared_settings import (
    QUIET_ZONE,
    SCALE,
    add_length_header,
    choose_size,
    data_positions,
    draw_patterns,
    mask_condition,
)


def encode_to_matrix(text):
    bits = add_length_header(text)
    n = choose_size(len(bits))

    matrix = np.zeros((n, n), dtype=np.uint8)
    draw_patterns(matrix)

    positions = data_positions(n)
    bits = bits.ljust(len(positions), "0")

    for k, (i, j) in enumerate(positions):
        value = int(bits[k])
        if mask_condition(i, j):
            value ^= 1
        matrix[i][j] = value

    return matrix


def save_qr(matrix, filename, scale=SCALE, quiet_zone=QUIET_ZONE):
    n = len(matrix)
    total = n + 2 * quiet_zone

    canvas = np.full((total, total), 255, dtype=np.uint8)
    canvas[quiet_zone:quiet_zone + n, quiet_zone:quiet_zone + n] = np.where(matrix == 1, 0, 255)

    img = cv2.resize(canvas, (total * scale, total * scale), interpolation=cv2.INTER_NEAREST)
    ok = cv2.imwrite(filename, img)
    if not ok:
        raise ValueError(f"Failed to write image: {filename}")


def main():
    text = "https://github.com/Neilaa03"
    output_file = "qr.png"

    matrix = encode_to_matrix(text)
    save_qr(matrix, output_file)


if __name__ == "__main__":
    main()
