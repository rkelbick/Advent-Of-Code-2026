# reads barcodes from file and returns the barcodes as a list of strs
def read_barcodes(filename: str) -> list:
    grid = []
    file = open(filename, 'r')
    grid = file.read().splitlines()
    file.close()
    return grid

# returns true if corrosponding characters in the barcodes are  equal ('?' is equal to any character)
def are_equivalent_barcodes(b1: str, b2: str) -> bool:
    if len(b1) != len(b2):
        return False

    for i in range(len(b1)):
        if b1[i] != '?' and b2[i] != '?' and b1[i] != b2[i]:
            return False
    return True

def permutate_char(barcode: str, index: int) -> list[str]:
    valid_chars = ['r', 'o', 'y', 'g', 'b', 'v']
    permutated_strs: list[str] = []
    for c in valid_chars:
        temp = list(barcode)
        temp[index] = c
        permutated_strs.append(''.join(temp))
    return permutated_strs

# try all permutations of substrings of beginning of barcode until a valid solution is reached
def count_instructions(barcode: str) -> int:
    num_instructions = 1
    while num_instructions < len(barcode):
        # initial substring is first num_instructions chars of the barcode
        sub_strs = [barcode[:num_instructions]]

        # find all permuations of substr
        i=0
        while i < len(sub_strs):
            for j, c in enumerate(sub_strs[i]):
                if c == '?':
                    sub_strs.extend(permutate_char(sub_strs[i], j))
                    sub_strs.pop(i)
                    i -= 1
                    break
            i += 1

        # create the test str by elongating the sub str
        test_strs: list = []
        for sub_str in sub_strs:
            test_strs.append(int(len(barcode)/len(sub_str))*sub_str + sub_str[:len(barcode)%len(sub_str)])

        # check if a test str is an equivalent barcode
        for test_str in test_strs:
            if are_equivalent_barcodes(barcode, test_str):
                return num_instructions

        num_instructions += 1

    return num_instructions

# executable part of script
barcodes = read_barcodes("data/data.txt")
instruction_count = 0
for barcode in barcodes:
    instruction_count += count_instructions(barcode)
print(f"Number of Instructions: {instruction_count}")
