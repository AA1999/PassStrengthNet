from checks import check_lz77, check_zxcvbn, conditional_entropy
from string import ascii_lowercase, ascii_uppercase, digits, punctuation
from secrets import choice


CHARSET = ascii_lowercase + ascii_uppercase + digits + punctuation


def check_manual_password(password: str) -> bool:
	return check_zxcvbn(password) and conditional_entropy(password) >= 36

def check_automated_password(password: str) -> bool:
	return check_lz77(password) and conditional_entropy(password) >= 36


def main():
	user_choice = int(input('Choose:\n 1. Manual password \n 2. Automatic generation'))
	match user_choice:
		case 1:
			strong_password = False
			password = ''
			while not strong_password:
				password = input('Enter your password: ')
				strong_password = check_manual_password(password)
			print(f'{password}\'s entropy is {conditional_entropy(password)} bits')
		case 2:
			length = 0
			while length < 20:
				length = int(input('Enter your length: '))
				if length < 20:
					print('Length of password is not enough for a strong password.')
			password = ''
			strong_password = False
			while not strong_password:
				password = ''.join(choice(CHARSET) for _ in range(length))
				strong_password = check_automated_password(password)
			print(f'{password}\'s entropy is {conditional_entropy(password)} bits')

if __name__ == "__main__":
	main()