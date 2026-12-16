import json

user = {
    "name": "Asha",
    "age": 28,
    "active": True,
    "skills": ["Python", "SQL"],
    "manager": None,
}

text = json.dumps(user)                 # dict -> JSON string
print(text)
# {"name": "Asha", "age": 28, "active": true, "skills": ["Python", "SQL"], "manager": null}

print(json.dumps(user, indent=4, sort_keys=True))   # pretty-printed