#!/usr/bin/env python3

text=input("Entre a string: ")
result = ""
for char in text:
	if char.isupper():
		result+=char.lower()
	elif char.islower():
		result+=char.upper()
	else:
		result+=char
print(result)
