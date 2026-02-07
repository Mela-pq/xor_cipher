import random

#print("Input text :")
#text=input()

text="HOLA"
print(text)

def texto_binario(text):
    
    binario=""

    for c in text:
                
        en_ascii=ord(c)
        #print(en_ascii)
        en_binario=bin(en_ascii)
        #print(en_binario)
        eliminar_0b=en_binario[2:]
        #print(eliminar_0b)
        octeto=eliminar_0b.zfill(8)
        #print(octeto)
        binario+= octeto
    
    return binario    

def crear_llave(longitud):
                
    keystream=""

    for i in range(longitud):
        keystream+=str(random.randint(0,1))
        print(keystream)
        
    return keystream
                            

def xor_cifrar(binario,keystream):

    resultado=""

    for x , y in zip(binario,keystream):
        if x==y:
            resultado+="0"
        else:
            resultado +="1"
            
    return resultado

binario=texto_binario(text)

keystream=crear_llave(len(binario))

encryptar= xor_cifrar(binario,keystream)
print("Cifrar:"+ encryptar)

desencryptar= xor_cifrar(encryptar,keystream)
print("decifrar :" + desencryptar)   
        
        
