import sys
file = open("abc.html", 'r')
balise=0
destroy=1
while 1:
    # read by character
    char = file.read(1)
    if not char:
        break
    if (char=='<'):
        destroy=1
        balise=1
    else:
        balise=0
    if (char=='>'):
        destroy=0
        balise=1
    if (balise==0 and destroy==0):
        if (char!=' '):
            print(char,end='')
file.close()
