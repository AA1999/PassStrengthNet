from math import log2
from string import ascii_uppercase, ascii_lowercase, punctuation, digits

from zxcvbn import zxcvbn

from LZ77 import LZ77Compressor

ACCEPTABLE_COMPRESSION_RATIO = 0.9
ACCEPTABLE_ZXCVBN_SCORE = 3
N_UPPER = len(ascii_uppercase)
N_LOWER = len(ascii_lowercase)
N_PUNCTUATION = len(punctuation)
N_DIGITS = len(digits)


def check_zxcvbn(password) -> bool:
	result = zxcvbn(password)
	return result['score'] >= ACCEPTABLE_ZXCVBN_SCORE


def check_lz77(password) -> bool:
	compressor = LZ77Compressor()
	result = compressor.compress(password)
	compression_ratio = len(result) / len(password)
	return compression_ratio > ACCEPTABLE_COMPRESSION_RATIO


def conditional_entropy(password: str) -> float:
	password_set = set(password)
	lower = password_set.intersection(ascii_lowercase)
	upper = password_set.intersection(ascii_uppercase)
	special = password_set.intersection(punctuation)
	numbers = password_set.intersection(digits)
	p_lower = len(lower) / len(password)
	p_upper = len(upper) / len(password)
	p_special = len(special) / len(password)
	p_numbers = len(numbers) / len(password)
	return p_lower * log2(N_LOWER) + p_upper * log2(N_UPPER) + p_special * log2(N_PUNCTUATION) + p_numbers * log2(N_DIGITS)