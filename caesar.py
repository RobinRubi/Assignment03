"""
File: caesar.py
Name:
------------------------------
This program demonstrates the idea of the Caesar cipher.

The user is first asked to enter a number that determines
how much the alphabet should be shifted to form a cipher
table. After that, any input string will be encrypted
using the generated cipher.
"""


# This constant shows the original order of alphabetic sequence.
ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def main():
    key = int(input("key: "))
    # 4

    new_alpha = shift_alpha(key)
    # WXYZABCDEFGHIJKLMNOPQRSTUV

    cipher = input("what's the ciphered string? ").upper()
    ans = ""

    for i in range(len(cipher)):
        ch = cipher[i] #密碼

        if ch in ALPHABET:
            sequence = new_alpha.find(ch)
            original_ch = ALPHABET[sequence]
            ans += original_ch

        else:
            ans += ch

    print("The deciphered string is: " + ans)

def shift_alpha(key):
    ans = ""
    ans += ALPHABET[26-key:]
    ans += ALPHABET[:26-key]
    return ans





# DO NOT EDIT CODE BELOW THIS LINE #

if __name__ == '__main__':
    main()
