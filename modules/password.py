from zxcvbn import zxcvbn
from getpass import getpass
import bcrypt

def check_streght(password):
    result = zxcvbn(password)
    score = result["score"]
    if score == 3:
        response = "Strong enough passwd of streght 3"
    elif score == 4 :
        response = "Good passwd of strenght 4"
    else:
        feedback = result.get("feedback")
        warning = feedback.get("warning")
        suggestion = feedback.get("suggestions")
        response = "Weak password score of " + str(score)
        response += "\nWarning "+ warning
        response += "\nSuggestion "
        for sug in suggestion:
            response += " "+ sug
    return response

def hash_pw(password):
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode(), salt) 
    return hashed
def verify_passwd(pw_attempt, hashed ):
    if bcrypt.checkpw(pw_attempt.encode(),hashed):
        return "Password is correct , Access Granted "
    return " Incorrect password , Access denied "



if __name__ == "__main__":
    while True : 
        password1 = getpass("enter a password : ")
        print(check_streght(password1))
        if check_streght(password1).startswith("Weak"):
            print("Please choose a stronger password")
        else:
            break
    hashed_password = hash_pw(password1)
    print("Your password hashed is ", hashed_password)
    attempt = getpass(" Enter a second password : ")
    print(verify_passwd(attempt, hashed_password))
