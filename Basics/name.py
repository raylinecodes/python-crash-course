name = "ada lovelace"
print(name.title())
print(name.upper())
print(name.lower())
#up above are methods in which you want the casing to be for your letters in your string
#below we are doing variables in strings
first_name = "ada"
last_name = "lovelace"
full_name = f"{first_name} {last_name}"
print(full_name)
print(f"Hello, {full_name.title()}")

message = f"Hello, {full_name.title()}!"
print(message)