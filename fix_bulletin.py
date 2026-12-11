import re

with open('update_bulletin.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix 1: Modify extract_bulletin_from_image to return (bulletin_data, ocr_content)
# Find the return statement at the end of the function and change it
old_return = '''        bulletin_data = {\n            \"issueDate\": issue_date,\n            \"bulletinNumber\": ocr_bulletin_number,\n            \"sourcePdf\": pdf_url,\n            \"page\": 1,\n            \"services\": parsed[\"services\"],\n            \"nextWeekPrayer\": parsed.get(\"next_week_prayer\", \"\")\n        }\n        return bulletin_data'''

new_return = '''        bulletin_data = {\n            \"issueDate\": issue_date,\n            \"bulletinNumber\": ocr_bulletin_number,\n            \"sourcePdf\": pdf_url,\n            \"page\": 1,\n            \"services\": parsed[\"services\"],\n            \"nextWeekPrayer\": parsed.get(\"next_week_prayer\", \"\")\n        }\n        return bulletin_data, content'''

if old_return in content:
    content = content.replace(old_return, new_return)
    print("Fixed function return signature")
else:
    print("Could not find old return signature, searching...")
    # Try alternative
    if 'return bulletin_data' in content:
        print("Found return bulletin_data but different context")
    else:
        print("Could not find return statement")

# Fix 2: Fix the unpacking at line 953
old_unpack = '                bulletin_data, ocr_content = extract_bulletin_from_image(img_b64, issue_date, info[\"bulletin_number\"], info[\"pdf_url\"])'
new_unpack = '                bulletin_data, ocr_content = extract_bulletin_from_image(img_b64, issue_date, info[\"bulletin_number\"], info[\"pdf_url\"])'

# Actually, the unpacking is already there but fails because the function 
# previously didn't return a tuple. Now that we changed the function return,
# the unpacking should work. But let me verify the current state.

with open('update_bulletin.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Done")
