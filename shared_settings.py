# Shared settings
SCALE = 10
QUIET_ZONE = 4
THRESHOLD = 128


def text_to_bits(text):
    return "".join(format(b, "08b") for b in text.encode("utf-8"))


def bits_to_text(bits):
    chars = []
    for i in range(0, len(bits), 8):
        byte = bits[i:i + 8]
        if len(byte) == 8:
            chars.append(int(byte, 2))
    return bytes(chars).decode("utf-8")


def add_length_header(text):
    payload = text_to_bits(text)
    byte_len = len(text.encode("utf-8"))
    header = format(byte_len, "016b")
    return header + payload


def extract_payload_bits(stream):
    byte_len = int(stream[:16], 2)
    payload_len = byte_len * 8
    return stream[16:16 + payload_len]


def draw_finder(matrix, top, left):
    # 7x7 finder pattern
    for i in range(7):
        for j in range(7):
            r = top + i
            c = left + j
            if i in (0, 6) or j in (0, 6):
                matrix[r][c] = 1
            elif 2 <= i <= 4 and 2 <= j <= 4:
                matrix[r][c] = 1
            else:
                matrix[r][c] = 0


def draw_patterns(matrix):
    n = len(matrix)

    # Finder patterns
    draw_finder(matrix, 0, 0)
    draw_finder(matrix, 0, n - 7)
    draw_finder(matrix, n - 7, 0)

    # Timing patterns
    for i in range(8, n - 8):
        bit = i % 2
        matrix[6][i] = bit
        matrix[i][6] = bit


def is_reserved(i, j, n):
    # Finder + 1-cell separator zones
    if i <= 7 and j <= 7:
        return True
    if i <= 7 and j >= n - 8:
        return True
    if i >= n - 8 and j <= 7:
        return True

    # Timing
    if i == 6 or j == 6:
        return True

    return False


def data_positions(n):
    positions = []
    col = n - 1
    upward = True

    while col > 0:
        if col == 6:
            col -= 1

        rows = range(n - 1, -1, -1) if upward else range(n)

        for row in rows:
            for current_col in [col, col - 1]:
                if not is_reserved(row, current_col, n):
                    positions.append((row, current_col))

        upward = not upward
        col -= 2

    return positions


def choose_size(required_bits):
    # Start from 21 like real QR V1, then odd sizes only
    n = 21
    while True:
        capacity = len(data_positions(n))
        if capacity >= required_bits:
            return n
        n += 2


def mask_condition(i, j):
    return (i + j) % 2 == 0
