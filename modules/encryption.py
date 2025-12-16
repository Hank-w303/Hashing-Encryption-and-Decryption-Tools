import secrets
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
#AES symmetric cryptography
from cryptography.hazmat.primitives.asymmetric import rsa,padding 
#RSA asymmetric crypttography
from cryptography.hazmat.primitives import hashes

def aes_de(message):
    key = secrets.token_bytes(32)#32 bit of key
    nonce = secrets.token_bytes(12)#iv (initialization vector )
    aes = AESGCM(key)
    chipertext  = nonce +  aes.encrypt(nonce, message.encode(), None)# none = dati aggiuntivi di autenticazione 
    plaintext = aes.decrypt(chipertext[:12],chipertext[12:],None)
    return key.hex(), chipertext.hex(),plaintext.decode()

def rsa_de(message):

    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    public_key = private_key.public_key()
    chipertext = public_key.encrypt(
            message.encode(),
            padding.OAEP(mgf = padding.MGF1(algorithm = hashes.SHA256()),
            algorithm= hashes.SHA256(),
            label = None
    )
    )
    plaintest = private_key.decrypt(
                chipertext,
                padding.OAEP(mgf= padding.MGF1(algorithm=hashes.SHA256()),
                algorithm = hashes.SHA256(),
                label = None
    )
    )
    
    return chipertext.hex(), plaintest.decode()


if __name__ == "__main__":
    print(aes_de("Hello AES!"))
    print(rsa_de("Hellp RSA!"))