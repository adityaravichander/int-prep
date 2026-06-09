# Manufacturing Quality role
# Python Prep - JSON fundamentals

# Functions I'll use the most
# loads -- JSON string -> python object
# dumps -- Python object -> JSON string
# load -- read JSON from file
# dump -- write JSON to a file

import json

# Parse JSON string into python dict
raw = '{"sensor_id": "S001", "value": 42.3, "status": "OK", "tags": ["temp", "active"]}'
data = json.loads(raw)

# access a field
print(data["sensor_id"])

# access a nested/list
print(data["tags"][0])

# safe access
print(data.get("missing", "default"))

# convert python dict back to JSON string
output = json.dumps(data, indent=5)
print(output)

# READ JSON from FILE (common)
# with open("data.json") as f:
#     data = json.load(f)

# WRITE JSON TO A FILE
with open("output.json", "w") as f:
    json.dump(data, f, indent=2)
    
