class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        digitstoLetter = {
            "2": "abc", "3": "def", "4": "ghi",
            "5": "jkl", "6": "mno",
            "7": "pqrs", "8": "tuv", "9": "wxyz"
        }

        res = []
        def helper(i, curr):
            if i == len(digits):
                res.append("".join(curr))
                return

            for ch in digitstoLetter[digits[i]]:
                curr.append(ch)
                helper(i + 1, curr)
                curr.pop()

        helper(0, [])
        return res