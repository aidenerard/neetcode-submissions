class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for word in strs:
            encoded += word
            encoded += "😭"
        return encoded
    def decode(self, s: str) -> List[str]:
        out = []
        start = 0
        for i in range(len(s)):
            if s[i] == "😭":
                out.append(s[start:i])
                start = i + 1
        return out