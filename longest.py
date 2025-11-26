# def longest_distinct_substring(s):
#     start = 0
#     max_len = 0
#     char_set = set()
#     longest_sub = ""

#     for end in range(len(s)):
#         while s[end] in char_set:
#             char_set.remove(s[start])
#             start += 1
#         char_set.add(s[end])
#         if end - start + 1 > max_len:
#             max_len = end - start + 1
#             longest_sub = s[start:end+1]

#     return longest_sub

# s = "FUTURE TECH"
# result = longest_distinct_substring(s)
# print("Longest distinct substring:",result)

s = "abcabcbb"
a = "" 
dict1 = {}
for i in range(len(s)):
    for j in s[i:]:
        if j not in a:
            a += j
        else:
            dict1[a] = len(a)
            a = ""
            break 
print(max(dict1.values()))
