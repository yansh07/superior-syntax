from contextlib import contextmanager

@contextmanager
def safe_database():
    print("1. DB Connection open")
    try:
        yield "db connection obj" #yahan "as db" ko value jati hai
    except ValueError as e:
        print(f"Error found: {e}")
        #cought error -> error yahin dab gaya (return true jaisa)
    finally:
        print("3. DB Connection closed -> chahe error aae ya na aae!!")

with safe_database() as db:
    print("2. Work going on...")
    raise ValueError("Wrong query!!")

print("4. Program proceed")

# Flow kaise chalta hai (yield ka jaadu)
# yield ke upar waala part = __enter__: with shuru hote hi 1. DB Connection Open chalta hai, 
# aur yield ke baad waali value as db mein assign hoti hai.

# Pause & with body (2): Function wahi yield par ruk jaata hai. Python andar ka block (2. Kaam chal raha hai...) chalata hai.
# Resume & finally (3): Block khatam ho ya error aaye, Python wapas yield ke aage aata hai:
# Agar tumne except mein error catch kar liya → suppress (True jaisa), 4 chalega.
# Agar except nahi likha (ya raise karke dobara phenk diya) → finally chalega aur error propagate (False jaisa) hoga.