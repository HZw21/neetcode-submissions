class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += s+"1337"
        return res
    def decode(self, s: str) -> List[str]:
        if s == "":
            return []
        return s.removesuffix("1337").split("1337")