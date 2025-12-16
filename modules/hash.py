import hashlib 
#text = "Hello world!"
#hash_object = hashlib.sha256(text.encode())
#hash_digest  = hash_object.hexdigest()
#print("SHA  hash of ",text ," is " , hash_digest )

def  hash_file(file_dir):
    h = hashlib.new("sha256")#è uguale a hashlib.sha256() solo che è vuoto senza variabile
    with open(file_dir,"rb") as  file:
        while True: #scorre il percorso file 
            chunck = file.read(1024)
            if chunck ==b"":
                break
            h.update(chunck)
    return h.hexdigest()

def verify_integrity(file1,file2):
    hash1 = hash_file(file1)
    hash2 = hash_file(file2)
    print("\nchecking integrity betwen ", hash1, " and ",hash2)
    if hash1 == hash2:
        return "file intact"
    return "FILE CORRUPT"

path = "/home/hank/Documenti/python_stuff/test_file/test.txt"
if __name__ == "__main__":
    print("SHA OF FILE IS ",hash_file(path))
    print(verify_integrity(path,path))