class Solution:
    def multiply(self, num1: str, num2: str) -> str:

        def convertDigit(s):
            match s:
                case "0":
                    return 0
                case "1":
                    return 1
                case "2":
                    return 2
                case "3":
                    return 3
                case "4":
                    return 4
                case "5":
                    return 5
                case "6":
                    return 6
                case "7":
                    return 7
                case "8":
                    return 8
                case "9":
                    return 9
        
        def base10(n):
            res = 0
            for i, c in enumerate(n):
                digit = convertDigit(c)
                for _ in range(len(n)-1-i):
                    digit *= 10
                res += digit
            return res

        x = base10(num1)
        y = base10(num2)

        return str(x * y)