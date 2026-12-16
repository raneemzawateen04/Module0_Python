#!/usr/bin/env python3

import sys 

num_perm=len(
sys.argv)
if num_perm>=1:
	print(f'parameters:{len(sys.argv)} ')
	for parm in range (1,num_perm):
		print(f'{parm} : {len(parm)}')
else:

	print('nano')

