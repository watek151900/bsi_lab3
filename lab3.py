from Crypto.Util import number

# Parametry
BLOCK_SIZE = 10
ALPHABET_SIZE = 256
KEY_SIZE = 768


def read_message(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

# podział na bloki


def split_blocks(message, size=BLOCK_SIZE):
    blocks = [message[i:i+size] for i in range(0, len(message), size)]
    return blocks

# zamiana bloków na liczby


def block_to_int(block):
    num = 0
    for char in block:
        num = num * ALPHABET_SIZE + ord(char)
    return num

# zamiana liczb na bloki


def int_to_block(number, block_len):
    chars = []
    for _ in range(block_len):
        chars.append(chr(number % ALPHABET_SIZE))
        number //= ALPHABET_SIZE
    return ''.join(reversed(chars))

# generacja kluczy


def generate_keys(bits=KEY_SIZE):
    e = 65537
    while True:
        p = number.getPrime(bits // 2)
        q = number.getPrime(bits // 2)
        n = p * q
        phi = (p - 1) * (q - 1)
        if number.GCD(e, phi) == 1:
            break
    d = number.inverse(e, phi)
    return (e, d, n)

# szyfrowanie bloku


def encrypt_block(block_num, e, n):
    return pow(block_num, e, n)

# odszyfrowywanie bloku


def decrypt_block(cipher_num, d, n):
    return pow(cipher_num, d, n)


input_path = "message.txt"
original_message = read_message(input_path)
print(original_message)
blocks = split_blocks(original_message)  # podział na bloki
block_lengths = [len(b) for b in blocks]  # zapamiętanie długości bloków
print(blocks)
number_blocks = [block_to_int(block)
                 for block in blocks]  # zamiana bloków na liczby
print(number_blocks)
e, d, n = generate_keys()  # generowanie kluczy
encrypted_blocks = [encrypt_block(b, e, n)
                    for b in number_blocks]  # enkrypcja bloków
print(encrypted_blocks)
decrypted_blocks = [decrypt_block(b, d, n)
                    for b in encrypted_blocks]  # dekrypcja bloków
decrypted_message_blocks = [int_to_block(
    b, block_lengths[i]) for i, b in enumerate(decrypted_blocks)]  # zamiana bloków na tekst
print(decrypted_message_blocks)
decrypted_message = ''.join(decrypted_message_blocks)
if blocks == decrypted_message_blocks:  # sprawdzenie poprawności
    print("Wiadomość odszyfrowana jest równa oryginalnej")
else:
    print("Wiadomość odszyfrowana jest równa oryginalnej")
print(decrypted_message)
