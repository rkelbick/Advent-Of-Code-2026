# reads barcodes from file and returns the barcodes as a list of strs
def read_barcodes(filename: str) -> list:
    grid = []
    file = open(filename, 'r')
    grid = file.read().splitlines()
    file.close()
    return grid

def count_instructions(barcode: str) -> int:
    num_instructions = 1
    while num_instructions <= len(barcode):
        sub_str = barcode[:num_instructions]
        test_str = int(len(barcode)/len(sub_str))*sub_str + sub_str[:len(barcode)%len(sub_str)]
        print(f"sub_str: {sub_str}, test_str: {test_str}")
        if test_str == barcode:
            break;
        num_instructions += 1

    return num_instructions

# executable part of script
barcodes = read_barcodes("data/test.txt")
instruction_count = 0
for barcode in barcodes:
    instruction_count += count_instructions(barcode)
print(instruction_count)
