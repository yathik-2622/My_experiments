# Input :['tan','tea','eat','tab','ate','bat']
# Output : [['tan'],['tab,'bat'],['tea','eat','ate']]



def anagram(words):
    groups = {}

    # group words by sorted characters
    for w in words :
        key = ''.join(sorted(w))
        groups.setdefault(key, []).append(w)
    
    #return grouped anagrams as a list of lists
    return list(groups.values())



words = ['tan','tea','eat','tab','ate','bat']
print(anagram(words))