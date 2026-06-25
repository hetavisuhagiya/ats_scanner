#!/usr/bin/env python
"""Quick phone extraction test"""

from utils.ats import extract_phone

# Test cases
tests = [
    ("hetavisuhagiya2007@gmail.com +91-9876543210", "+91-9876543210"),
    ("Call me at 9876543210", "9876543210"),
    ("Phone: (123) 456-7890", "(123) 456-7890"),
    ("Contact: +1-555-123-4567", "+1-555-123-4567"),
    ("No phone here", None),
    ("Just numbers like 2007 in email", None),
]

print("\n🧪 Phone Extraction Tests:\n")
for text, expected in tests:
    result = extract_phone(text)
    status = "✅" if result == expected else "❌"
    print(f"{status} Input: {text}")
    print(f"   Expected: {expected} | Got: {result}\n")
