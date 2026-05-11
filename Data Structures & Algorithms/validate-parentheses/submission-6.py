class Solution:
    def isValid(self, s: str) -> bool:
        closing = {
            "(": ")",
            "[": "]",
            "{": "}"
        }
        opening_brackets = []
        for ch in s:
            if (ch in closing.keys()):
                opening_brackets.append(ch)
            elif len(opening_brackets) > 0:
                if ch == closing[opening_brackets[-1]]:
                    opening_brackets.pop(-1)
                else:
                    return False
            else:
                return False
        return len(opening_brackets) == 0
