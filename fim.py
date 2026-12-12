import hashlib

def hash_file(file_path):
	hash_object = hashlib.sha256()

	with open(file_path, "rb") as file:
		while True:
			chunk = file.read(8192)
		
			if not chunk:
				break
			hash_object.update(chunk)
	return hash_object.hexdigest()

print(hash_file("test_files/example.txt"))
print(hash_file("test_files/second.txt"))
