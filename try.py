try:
    # 1. Input लेना
    NAME = input("WHAT IS YOUR NAME? ")
    TASK = input("WHAT DID YOU DO TODAY? ")

    # 2. फाइल में लिखना (यहाँ 'with' का ध्यान रखें)
    with open("my_diary.txt", "a") as file:
        file.write(f"Name: {NAME} | Task: {TASK} \n")
    
    print("saved to your diary")

    
    print("\n--- your diary entries ---")
    with open("my_diary.txt", "r") as file:
        content = file.read()
        print(content)

except Exception as e:
    print(f"Oops! something went wrong: {e}")