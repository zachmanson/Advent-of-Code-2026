import os

dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(dir, 'input.txt')

with open(file_path, 'r') as f:
    barcodes = [line.rstrip('\n') for line in f]


def valid_pattern(barcode: str, pattern_len: int) -> bool:
    required_colors = {}
    for i, color in enumerate(barcode):
        if color == '?':
            continue

        pattern_pos = i % pattern_len
        if pattern_pos in required_colors and required_colors[pattern_pos] != color:
            return False
        required_colors[pattern_pos] = color

    return True


def shortest_pattern_len(barcode: str) -> int:
    for pattern_len in range(1, len(barcode) + 1):
        if valid_pattern(barcode, pattern_len):
            return pattern_len


total_instructions = sum(shortest_pattern_len(b) for b in barcodes)
print(total_instructions)

#part 2
big_barcode = ''.join(barcodes)
print(shortest_pattern_len(big_barcode))