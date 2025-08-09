'''sentence = input("Enter a sentence: ")

wordSet = set(sentence.lower().split())
print(f"Number of Unique Words: {len(wordSet)}")
print(f'Unique words : {wordSet}')'''

'''friendOne = input("Enter the name of first friend : ")
friendTwo = input("Enter the name of second friend : ")
HobbiesOne = set(input(f"Enter the hobbies of {friendOne.title()} (comma separated): ").split(','))
HobbiesTwo = set(input(f"Enter the hobbies of {friendTwo.title()} (comma separated): ").split(','))
AllHobbies = set(HobbiesOne.union(HobbiesTwo))
CommonHobbies = set(HobbiesOne.intersection(HobbiesTwo))
OnlyFirst = set(AllHobbies.difference(HobbiesOne))
print(f"Common Hobbies: {OnlyFirst}")'''

wordSet = {"apple", "banana", "cherry", "date", "elderberry", "fig", "grape","grape","apple","banana"}
li = list(wordSet)

def Search(word):
    if word in li:
        print(f"{word} is present in the set.")
    else:
        print(f"{word} is not present in the set.")     