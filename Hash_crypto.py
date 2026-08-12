from modules.hash import hash_file, verify_integrity
from modules.encryption import rsa_de,aes_de
from modules.password import verify_passwd,check_streght,hash_pw
from modules.password import getpass
import time
def menu():
    print("-------- MENU --------")
    print("1) hashing of file  (sha256) \n")
    print("2)  check file integrity (sha256) \n")
    print("3) AES simmetric encrypt/decrypt\n")
    print("4) RSA asimmetric encrypt/decrypt\n")
    print("5) password manager \n")
    print("0) exit\n")

running = True
while running:
    menu()
    choice = input("Enter choice (0-5) : ")
    if choice == "0" :
        break
    elif choice == "1":
        try : 
            path = input("Enter a path file to hash : ")
            print("\n Hash of file is : ",hash_file(path))
        except Exception as e:
            print("Path not found.")
    elif choice == "2":
        path1 = input("Enter the first path file to hash : ")
        path2 = input("Enter the second path file to hash : ")
        print(verify_integrity(path1,path2))
    elif choice == "3":
        message = input("Enter the message to encrypt with AES (Simmetric encryption/decryption) : ")
        key,chipertext,plaintext = aes_de(message)
        print("AES key is ",key)
        print("AES chipertext is  ",chipertext)
        print("AES plaintext",plaintext)
    elif choice == "4":
        text = input("Enter the message to encrypt with RSA (Asimmetric encryption/decryption) : ")
        chipertext1, plaintext1 = rsa_de(text)
        print("\n RSA chipertext is ",chipertext1)
        print("\n RSA plaintext is ",plaintext1)
        break
    elif choice == "5":
            while True:
                password = getpass(" Enter a password to check the streght : \n")
                print(check_streght(password))
                if check_streght(password).startswith("Weak"):
                    print("Please choice a stronger password ")
                else:
                    break
            password1 = input(" Enter a password to hash : \n")
            print(hash_pw(password1))
            attempt = getpass(" Enter a second password to verify the hash  : ")
            hash_verify = hash_pw(password1)
            try:
                print(verify_passwd(attempt,hash_verify))
            except KeyError as e:
                print("HASH not valid ")
                break 
    elif choice == "0":
        print("closing ...")
        time.sleep(2.5)
        running = False
    else:
        print("Invalid choice")
        break

            
        



