class Solution:
    def validIPAddress(self, queryIP: str) -> str:

        # Check IPv4
        if '.' in queryIP:
            parts = queryIP.split('.')

            if len(parts) != 4:
                return "Neither"

            for part in parts:
                if not part.isdigit():
                    return "Neither"

                if len(part) == 0 or len(part) > 3:
                    return "Neither"

                if len(part) > 1 and part[0] == '0':
                    return "Neither"

                if int(part) > 255:
                    return "Neither"

            return "IPv4"

        # Check IPv6
        if ':' in queryIP:
            parts = queryIP.split(':')

            if len(parts) != 8:
                return "Neither"

            for part in parts:
                if len(part) == 0 or len(part) > 4:
                    return "Neither"

                for ch in part:
                    if ch not in "0123456789abcdefABCDEF":
                        return "Neither"

            return "IPv6"

        return "Neither"