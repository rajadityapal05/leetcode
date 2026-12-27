class Solution:
    def maskPII(self, s: str) -> str:
        s = s.lower()

        # Email address
        if '@' in s:
            name, domain = s.split('@')
            return name[0] + "*****" + name[-1] + "@" + domain

        # Phone number
        digits = ""

        for ch in s:
            if ch.isdigit():
                digits += ch

        local = "***-***-" + digits[-4:]

        country = len(digits) - 10

        if country == 0:
            return local
        else:
            return "+" + "*" * country + "-" + local