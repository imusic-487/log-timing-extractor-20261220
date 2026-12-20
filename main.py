from os import environ as e,listdir
from re import findall
open(e.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+(f:=listdir(i:=e.get('MAKEFUN_INPUT_DIR','/input'))[0])[:-2]+'out','w').write(str(sum(map(int,findall(rb'took=(\d{1,30})ms',open(i+'/'+f,'rb').read())))))
