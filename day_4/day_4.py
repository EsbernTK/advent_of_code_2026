

def read_input(file_path):
    with open(file_path, 'r') as file:
        return [line.strip() for line in file.readlines()]


def dummy_inputs_1():
    return ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]

def dummy_outputs_1():
    return [3, 2, 5, 4,1,1]

def dummy_inputs_2():
    return ["rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"]

def dummy_outputs_2():
    return [16]

def reprint_label(label):
    for i in range(len(label)):
        seq = ["?" for _ in range(i+1)]
        found = True
        for j in range(len(label)):
            seq_ind = j % (i+1)
            if seq[seq_ind] == "?":
                seq[seq_ind] = label[j]
            elif label[j] != "?" and seq[seq_ind] != label[j]:
                found = False
                break

        if found:
            for k in range(len(seq)):
                if seq[k] == "?":
                    seq[k] = "r"
            return "".join(seq)

def reprint_labels(labels):
    sequences = [reprint_label(label) for label in labels]
    seq_lens = [len(seq) for seq in sequences]
    return sum(seq_lens)


def main_1():
    inputs = dummy_inputs_1()
    outputs = dummy_outputs_1()

    for i in range(len(inputs)):
        result = reprint_labels([inputs[i]])
        assert result == outputs[i], f"Test case {i+1} failed: expected {outputs[i]}, got {result}"
        print(f"Test case {i+1} passed: expected {outputs[i]}, got {result}")

    inputs = read_input("input.txt")
    result = reprint_labels(inputs)
    print(f"Result for input.txt: {result}")

def main_2():
    inputs = dummy_inputs_2()
    outputs = dummy_outputs_2()

    for i in range(len(inputs)):
        result = reprint_labels([inputs[i]])
        assert result == outputs[i], f"Test case {i+1} failed: expected {outputs[i]}, got {result}"
        print(f"Test case {i+1} passed: expected {outputs[i]}, got {result}")

    inputs = read_input("input.txt")
    inputs = ["".join(inputs)]
    result = reprint_labels(inputs)
    print(f"Result for input.txt: {result}")

if __name__ == "__main__":
    main_1()
    main_2()