prompt = str(input("Enter your Prompt: "))
def main(a):
    a = wait(a)
    print(a)

def wait(pt):
    return pt.replace(" ","...")

main(prompt)
