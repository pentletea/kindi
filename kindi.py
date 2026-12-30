import random
import os
import sys

alphabet = 'abcdefghijklmnopqrstuvwxyz'

def get_plain_text():
	text_dir = './texts'
	files = os.listdir(text_dir)
	chosen_file = random.choice(files)
	chosen_file_path = text_dir+'/'+chosen_file
	with open(chosen_file_path, 'r') as file:
		plain_text = file.read()
	return plain_text

def generate_alphabet(alphabet):
	alphabet_list = list(alphabet)
	random.shuffle(alphabet_list)
	lower_alphabet = ''.join(alphabet_list)
	upper_alphabet = lower_alphabet.upper()
	my_alphabet = [upper_alphabet, lower_alphabet]
	return my_alphabet

def encrypt(my_alphabet, plain_text):
	encrypted_text = ''
	for character in plain_text:
		if character.isupper():
			enc_char_index = (my_alphabet[0].find(character) + 13) % 26
			encrypted_text += my_alphabet[0][enc_char_index]
		elif character.islower():
			enc_char_index = (my_alphabet[1].find(character) + 13) % 26
			encrypted_text += my_alphabet[1][enc_char_index]
		else:
			encrypted_text += character
	return encrypted_text
	
def count_frequency(text, alphabet):
	lower_txt = text.lower()
	frequency = {}
	for character in lower_txt:
		if character in alphabet:
			frequency.setdefault(character, 0)
			frequency[character] += 1
	total_letters = sum(frequency.values())
	for c in frequency:
		frequency[c] = (frequency[c]/total_letters) * 100
	for c, f in frequency.items():
		print(c + ': ' + str(round(f, 2)) + '%')

def general_frequency():
	frequency = {'e': 12.5, 't': 9.3, 'a': 8.0, 'o': 7.6, 'i': 7.6, 'n': 7.2,
				's': 6.5, 'r': 6.3, 'h': 5.1, 'l': 4.1, 'd': 3.8, 'c': 3.3,
				'u': 2.7, 'm': 2.5, 'f': 2.4, 'p': 2.1, 'g': 1.9, 'w': 1.7,
				'y': 1.7, 'b': 1.5, 'v': 1.0, 'k': 0.8, 'x': 0.2, 'j': 0.15,
				'q': 0.10, 'z': 0.07}
	for c, f in frequency.items():
		print(c + ': ' + str(f) + '%')

def get_help():
	print('h: show this summary')
	print('e: show original encrypted text')
	print('f: show frequency of each letter in the current text')
	print('g: show general frequency of letters in English')
	print('s: swap a letter for another')
	print('c: show current text with the changes made so far')
	print('r: restore text to original encrypted state')
	print('q: quit')

def swap(text, alphabet):
	letters = input('Enter two letters to swap (e.g. "ab"): ').strip()
	if len(letters) != 2 or letters[0] not in alphabet or letters[1] not in alphabet or letters[0] == letters[1]:
		print('Invalid input. Try again.')
		return text
	letter1, letter2 = letters
	table = {letter1: letter2, letter2: letter1, letter1.upper(): letter2.upper(), letter2.upper(): letter1.upper()}
	return ''.join(table.get(character, character) for character in text)

def main():
	print(' _   __                  _          ____     _')
	print('| | / /  _              | |  _      |  |    //')
	print('| |/ /  |_|  ____     __| | |_|    _|__|_  //')
	print('|   \\    _  |  _  \\  / _  |  _    /      \\//')
	print('| |\\ \\  | | | | | | | |_| | | |  (        /')
	print('|_| \\_\\ |_| |_| |_|  \\____| |_|   \\______/')
	print('                                   /____\\    \n')
	print('In this game a message is encrypted with a substitution cipher and you must crack it using frequency analysis.\n')
	my_alphabet = generate_alphabet(alphabet)
	plain_text = get_plain_text()
	encrypted_text = encrypt(my_alphabet, plain_text)
	current_text = encrypted_text
	print('Commands')
	get_help()
	while current_text != plain_text:
		command = input('> ')
		if command == 'h':
			get_help()
		elif command == 'f':
			count_frequency(current_text, alphabet)
		elif command == 'e':
			print(encrypted_text)
		elif command == 'c':
			print(current_text)
		elif command == 's':
			current_text = swap(current_text, alphabet)
			print('\n' + current_text)
		elif command == 'r':
			current_text = encrypted_text
			print(current_text)
		elif command == 'g':
			general_frequency()
		elif command == 'q':
			sys.exit()
		else:
			print('Invalid command. Try again.')
	print("\nCongratulations! You've cracked the cipher!\n")

if __name__ == '__main__':
	main()
