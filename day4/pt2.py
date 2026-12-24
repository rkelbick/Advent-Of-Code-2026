# reads barcode from file and returns the barcodes as a single str without new lines
def read_barcode(filename: str) -> str:
    grid = []
    file = open(filename, 'r')
    grid = file.read().splitlines()
    file.close()
    barcode = ''
    for s in grid:
        barcode += s
    return barcode

# returns true if all characters in the bucket are equal ('?' is equal to any character)
# use only on strs of length 1
def is_uniform_bucket(bucket: list[str]) -> bool:
    used_chars: list[str] = []
    for c in bucket:
        if c != '?' and len(used_chars) == 0:
            used_chars.append(c)
        elif c != '?' and c != used_chars[0]:
            return False
    return True

# finds min number of instructions required to construct the barcode
def count_instructions(barcode: str) -> int:
    num_instr = 1 # num_instructions
    success: bool = False
    while num_instr < len(barcode) and not success:
        success = True
        # create buckets of chars that need to be equal for num_instr
        buckets: dict[int, list[str]] = {}

        # populate buckets
        for i, c in enumerate(barcode):
            buckets.setdefault(i%num_instr, []).append(c)

        # check if buckets are uniform
        # if non uniform increate num_instr
        for i, bucket in buckets.items():
            if not is_uniform_bucket(bucket):
                success = False
                num_instr += 1
                break

    return num_instr

# executable part of script
barcode = read_barcode("data/data.txt")
instruction_count = count_instructions(barcode)
print(f"Number of Instructions: {instruction_count}")
