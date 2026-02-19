


def find_missing(nums):
    nums.sort()
    missing= []
    expected = 1
    for num in nums:
        while num>expected:
            missing.append(expected)
            expected +=1
        expected +=1
    return missing
numbers=[1,2,4,6]
print("missing numbers:",find_missing(numbers))

#map
l=[1,2,3,4,5]
abc=map(lambda x:x**2,l)
print(list(abc))

xyz=filter(lambda x:x%2==0,l)
print(list(xyz))

from functools import reduce
mno=reduce(lambda x,y:x+y,l)
print(mno)

s1= "listen"
s2 = "silent"
if sorted(s1) == sorted(s2):
    print("Anagrams")

