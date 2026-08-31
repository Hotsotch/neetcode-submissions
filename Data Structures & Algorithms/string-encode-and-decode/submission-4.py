class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        for i in range(len(strs)):
            join = (str(len(strs[i])) + "#" + strs[i])
            output = output + join
        
        return output

    def decode(self, s: str) -> List[str]:
        arr = []
        marker = 0
        while marker < len(s):
            print(marker)
            nidx = s.find("#", marker)
            num = int(s[marker:nidx])
            print(num)
            add = s[nidx + 1: nidx + num + 1]
            print(add)
            arr.append(add)
            marker = nidx + num + 1
        

        return arr
