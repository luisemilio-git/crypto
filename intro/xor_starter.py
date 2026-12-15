
string = "label"

resultado = []
num = 13
for i in string:
    resultado.append(chr(ord(i) ^ num))
print("".join(resultado))
