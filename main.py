from os import getenv,listdir
from re import findall
i=getenv('MAKEFUN_INPUT_DIR','/input');o=getenv('MAKEFUN_OUTPUT_DIR','/output');f=listdir(i)[0]
open(o+'/'+f[:-3]+'.out','w').write(str(sum(map(int,findall(rb'took=(\d{1,30})ms',open(i+'/'+f,'rb').read())))))
