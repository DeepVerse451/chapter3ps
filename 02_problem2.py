
#print(letter.replace("<|Name|>", "gagan").replace("<|Date|>", "200 BC"))

name = input("enter you name ")
date = input("when got selected ")

letter = f'''
            Dear {name},
            You are selected!
            {date}
            '''

print(letter)

