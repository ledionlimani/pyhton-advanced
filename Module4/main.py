name={'john','alex','alice'}
for s_name in name:
    print(s_name)

    sentence= 'hello world'
    for character in sentence:
        if character.isalpha():
            print(character)

numbers=[1,2,3,4,5,6,7,8,9]
target=4
for number in numbers:
    print(number)
    if number == target:
        print("Target founnd")
        break

count = 1
while count < 5:
    print(count)
    count = count + 1
