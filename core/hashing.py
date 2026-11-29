
import hashlib


def calculate_file_hash(file_path):
    """
    Calculate the SHA-256 hash of a file.
    """

    sha256_hash = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            while True:
                chunk = file.read(4096)

                if not chunk:
                    break

                sha256_hash.update(chunk)

        return sha256_hash.hexdigest()

    except OSError as error:
        print(f"Error hashing file: {error}")
        return None
