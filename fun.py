s=" HELLO "
print(s.capitalize())
print(s.upper())
print(s.lower())
print(s.title())
print(s.strip())
print(s.rstrip())
print(s.lstrip())
print(s.startswith(" HE"))
print(s.endswith("LLO "))
print(s.find("l")) # provide -1 if element not in string
print(s.index("H")) #provide an error if given element not in string
print(s.replace("l","x"))
print(s.split("L"))
print(".".join(["a","b",s]))
