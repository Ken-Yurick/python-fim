import hashlib
from pathlib import Path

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

for item in items:
	if item.is_file():
		digest = hash_file(item)
		print(item, digest)
