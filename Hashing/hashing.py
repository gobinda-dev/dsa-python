numbers = [23, 34, 45, 56, 45, 46, 56, 23, 23]
n = 9
# Precompute
hash = {}
for num in numbers:
    if num in hash:
        hash[num] += 1
    else:
        hash[num] = 1

search = [45, 34, 36, 23, 45]
for num in search:
    if num in hash:
        print(f"The {num} appear ", hash[num], "times")
    else:
        print(f"The {num} appear ", 0, "times")

# Character hashing
# Brute method
s = "fsjgsdhgjghfbnd"
search_char = "dskhfgeudhhd"
dict_hash = {}
count = 0
for char_ in s:
    if char_ in dict_hash:
        # precompute:
        dict_hash[char_] += 1
    else:
        dict_hash[char_] = 1
print(dict_hash)

for ch in search_char:
    if ch in dict_hash :
        print(f"The {ch} appear ", dict_hash[ch], "times")
    else:
        print(f"The {ch} appear ", 0, "times")


#  But for the Q characters to search in the N number of arrays or list
#  We use character hashing
