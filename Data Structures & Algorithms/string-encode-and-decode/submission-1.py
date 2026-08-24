class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = f"{len(strs):03d}"
        for word in strs:
            encoded += f"{len(word):03d}"
        for word in strs:
            encoded += word
        return encoded
    def decode(self, s: str) -> List[str]:
        out = []
        length = int(s[0:3])
        start = 3 + length * 3
        for i in range(length):
            index = int(s[3 + i*3: 6 + i*3])
            out.append(s[start:start + index])
            start += index
        return out