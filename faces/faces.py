def main():
    facein = input("enter your prompt: ")
    print(convert(facein))

def convert(emo):
    a = emo.replace(":)","🙂")
    a = a.replace(":(","🙁")
    return a

main()
