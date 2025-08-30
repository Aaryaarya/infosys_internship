# Indexing and len()

# Indexing → get character from string using position
# start from 0, to n-1 ,negative index → from end

name = "ravi"
print(name[0])  # r
print(name[1])  # a
print(name[2])  # v
print(name[3])  # i
print(name[-1])  # i → last char
print(name[-2])  # v → second last char

# Error if index out of range
# print(name[10])  # IndexError

# len()  gives number of characters in string
word = "python"
print(len(word))  # 6



word = input("Enter a word: ")  # eg: hello
print("First letter =", word[0])
print("Last letter =", word[-1])
print("Length =", len(word))


name = "AryaShree"
print(name[0] + name[4] + name[-1])  # ASh → first, fifth, last
