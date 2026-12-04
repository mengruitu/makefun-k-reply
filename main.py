LINE = "I replied ‘k’ because I mistook your heartfelt message for a CAPTCHA and failed every square containing feelings."

# The entry must contain between 1 and 280 characters.
if not 1 <= len(LINE) <= 280:
    raise ValueError("LINE must be 1 to 280 characters")

with open("/output/entry.txt", "w", encoding="utf-8", newline="") as entry:
    entry.write(LINE)
