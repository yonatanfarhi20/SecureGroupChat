import matrix as m
import matrixList as mList

def pad_text(text):
    if len(text) % 4 == 0:
        return text
    return text + (' ' * (4 - (len(text) % 4)))
def text_to_numbers(text):
    ascii_values=[float(ord(char))for char in text]
    return ascii_values
def numbers_to_matrices(numbers):
    return mList.MatrixList(*[
            m.Matrix(numbers[i],numbers[i+1],numbers[i+2],numbers[i+3])
            for i in range(0,len(numbers),4)
         ]
    )
def matrices_to_numbers(matrices):
    return[x for y in matrices for x in y]
def numbers_to_text(numbers):
    text=''
    for i in numbers:
        text+=chr(round(i))
    return text.strip()
def encrypt(text,key):
    pad_t=pad_text(text)
    numbers=text_to_numbers(pad_t)
    matrices=numbers_to_matrices(numbers)
    matrices_crypto=matrices*key
    numbers_crypto=matrices_to_numbers(matrices_crypto)
    t_crypto=numbers_to_text(numbers_crypto)
    return t_crypto
def decrypt(text_crypto,key):
    numbers_crypto=text_to_numbers(text_crypto)
    matrices_crypto=numbers_to_matrices(numbers_crypto)
    matrices=matrices_crypto/key
    numbers=matrices_to_numbers(matrices)
    text=numbers_to_text(numbers)
    return text


