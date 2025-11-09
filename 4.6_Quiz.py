import json

myVar = '{"name": "Bob", "languages": ["English", "French"]}'

# Convert JSON string to Python dictionary
data = json.loads(myVar)

# Count how many key-value pairs are inside the object
count = len(data)

print(count)