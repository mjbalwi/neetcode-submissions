class Solution:
    def isValid(self, s: str) -> bool:
        closedOpen = { "}" : "{", 
                        ")" : "(", 
                        "]" : "[" }
        record = []

        for c in s:
            print(record)
            if c not in closedOpen:
                record.append(c)
            elif record and record[-1] == closedOpen[c]:
                record.pop()
            else:
                return False
        

        return len(record) == 0

        