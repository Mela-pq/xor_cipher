import random

#1.-crear el def 
#2.-transformar de letras en binario(primero se transforma en ascii)
#3.-creamos la clave en unrango de 0 y 1 consultar que es xor y como generar??
#4.-REalizamox xor
#xor es un metodo en el cual se usa la tabla de verdad
#text / keystream
# 0  y  0 = 0
# 0  y  1 = 1
# 1  y  0 = 1
# 1  y  1 = 0


def texto_binario(text):
    
    binario=""

    for c in text:
                
        en_ascii=ord(c)
        en_binario=bin(en_ascii)
        eliminar_0b=en_binario[2:]
        octeto=eliminar_0b.zfill(8)
        binario+= octeto
    
    return binario    

def crear_llave(longitud):
                
    keystream=""

    for i in range(longitud):
        keystream+=str(random.randint(0,1))
        
    return keystream
                            

def xor_cipher(binario,keystream):

    resultado=""
#compara la clave con el texto donde 
# x=binario texto
#y=binario llave 

    for x , y in zip(binario,keystream):
        if x==y:
            resultado+="0"
        else:
            resultado +="1"
            
    return resultado

print("Input text :")
text=input()

#llama al def 

#transforma el texto en binario
binario=texto_binario(text)

#crea la llave 
keystream=crear_llave(len(binario))

#se comparany se genera la encriptacion
encryptar= xor_cipher(binario,keystream)

print("Cifrar:"+ encryptar)

# se realiza el decifrado
desencryptar= xor_cipher(encryptar,keystream)
print("decifrar :" + desencryptar)   
        
        
