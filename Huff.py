class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

def build_huffman_tree(char_freq):
    nodes = [Node(char, freq) for char, freq in char_freq]
    while len(nodes) > 1:
        nodes.sort(key=lambda x: x.freq)
        left = nodes.pop(0)
        right = nodes.pop(0)
        new_node = Node(None, left.freq + right.freq)
        new_node.left = left
        new_node.right = right
        nodes.append(new_node)
    return nodes[0]

def generate_codes(node, code="", codes=None):
    if codes is None:
        codes = {}
    if node is None:
        return codes
    if node.char is not None:
        # if single char, ensure a code exists
        codes[node.char] = code if code != "" else "0"
        return codes
    generate_codes(node.left, code + "0", codes)
    generate_codes(node.right, code + "1", codes)
    return codes

# Main
n = int(input("Enter total number of characters: "))
char_freq = []
for i in range(n):
    ch = input(f"Enter character {i+1}: ")
    freq = int(input(f"Enter frequency of '{ch}': "))
    char_freq.append((ch, freq))

root = build_huffman_tree(char_freq)
codes = generate_codes(root)

print("\nCharacter | Frequency | Huffman Code")
print("------------------------------------")
for char, freq in char_freq:
    print(f"   {char}      |   {freq:<8}  |   {codes[char]}")
