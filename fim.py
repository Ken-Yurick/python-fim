import hashlib
from pathlib import Path
import json

def hash_file(file_path):
	hash_object = hashlib.sha256()

	with open(file_path, "rb") as file:
		while True:
			chunk = file.read(8192)
		
			if not chunk:
				break
			hash_object.update(chunk)
	return hash_object.hexdigest()

dir_path = input("Enter Directory Path: ")

dir_path_obj = Path(dir_path)

items = dir_path_obj.rglob("*")

file_hashes = {}

baseline_path = Path("baseline.json").resolve()

for item in items:
	if item.is_file() and item.resolve() != baseline_path:
		path_string = str(item)
		digest = hash_file(item)
		file_hashes[path_string] = digest

#with open("baseline.json", "w") as file:
#	json.dump(file_hashes, file, indent=4)
#print("Baseline Created")

with open("baseline.json", "r") as file:
	baseline_hashes = json.load(file)
