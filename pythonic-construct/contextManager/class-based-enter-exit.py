class SafeDatabase:
    def __enter__(self):
        print("1. DB Connection Open")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("3. DB Connection closed - chahe error aae ya na aaye")
        if exc_type:
            print(f"Found error: {exc_val}")
            return True #true return karne se error yahi dab jata hai aur code crash nahi hota
        #agar false return karta to valueerror/error bahar aata aur code crash hota

with SafeDatabase() as db:
    print("2. Work is ongoing")
    raise ValueError("Wrong query")

print("4. Program proceeded safely")