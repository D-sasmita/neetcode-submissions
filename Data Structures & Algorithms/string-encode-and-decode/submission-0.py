class Solution:

    def encode(self, strs: List[str]) -> str:
        result =""
        for word in strs:
            result += str(len(word)) + "#" + word
        return result

    def decode(self, s: str) -> List[str]:
        result = []
        i=0
        while i < len(s):
            j=i
            while s[j] != "#":
                j += 1
            #extract the length  before #
            length = int(s[i:j])
            #move i to the begining of actual word 
            i = j + 1
            #extract the word using its length
            word = s[i:i+length]
            #add the decode word to the list
            result.append(word)
            #move i to the begining of next word
            i+=length
        return result

