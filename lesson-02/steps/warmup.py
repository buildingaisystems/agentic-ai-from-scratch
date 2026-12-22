# 1. a name for a value
amount = 310.00
question = "Does this refund need a second approver?"
print(amount)

# 2. a list
pages = ["policy-register.md", "refund-policy-v7.md"]
pages.append("refund-policy-v8.md")
print(pages[0])

# 3. a dictionary
message = {"role": "user", "content": question}
print(message["content"])
print(message.get("tool_calls"))


# 4. a function
def needs_second(amount, limit):
    return amount > limit


print(needs_second(310.00, 247.50))

# 5. if
if needs_second(amount, 247.50):
    print("second approver needed")
else:
    print("no second approver needed")

# 6. loops
for page in pages:
    if page == "refund-policy-v8.md":
        print("found it:", page)
        break
    print("not this one:", page)

calls = 0
while calls < 6:
    calls = calls + 1
    print("model call", calls)
