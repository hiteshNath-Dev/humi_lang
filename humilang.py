import sys
import time

def slow_print(text):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(0.03)
    print()

def compile_humilang(code):
    slow_print("Compiling HUMILANG...")
    time.sleep(1)
    slow_print("Parsing emotions...")
    time.sleep(1)

    if "hug()" in code:
        slow_print("hug() executed 🤗")
    if "chocolate++" in code:
        slow_print("chocolate++ 🍫")
    if "say(" in code:
        slow_print("Message delivered 💌")

    if "ignore()" in code:
        slow_print("❌ RuntimeError: ignore() is not supported 😤")
        return
    
    slow_print("No errors found 💖")
    slow_print("Relationship status: STABLE ✅")
    slow_print("Running forever with her... ♾️❤️")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 humilang.py <file.humi>")
        sys.exit(1)

    with open(sys.argv[1], "r") as file:
        code = file.read()

    compile_humilang(code)
        

        

