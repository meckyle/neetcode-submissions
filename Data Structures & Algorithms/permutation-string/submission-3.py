class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        s1 = sorted(s1)

        window = len(s1)

        right = window - 1
        left = 0

        while right < len(s2):
            string = ""
            for i in range(left, right + 1):
                string+= s2[i]
            string = sorted(string)
            if string == s1:
                return True
            left +=1
            right +=1

        return False

















































        

#         #goal rn is to check for every possible permuation

#         #we can check the length of s1, thats the size of our window,
#         #we slide that window across, every time we slide we put everything from that window in a map
#         #we then compare maps, if the same, then true

#         map1 = {}

#         for s in s1:
#             map1[s] += 1
        
#         map2 = {}

#         windowlen = len(s1)
#         # for i in range(len(s2) - windowlen + 1):
#         #     window = arr[i : i + windowlen]

#         x = 0

#         for left in range(len(s2) - windowlen + 1):
#             map2[s2[left]] += 1
#             x += 1

# b









        


        