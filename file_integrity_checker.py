import os
import hashlib

def calculate_hash(file_path):
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as f:
        while chunk := f.read(4096):
            sha256.update(chunk)
    return sha256.hexdigest()

def store_hashes(folder_path):
    hashes = {}
    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):
            hashes[file] = calculate_hash(file_path)

    return hashes

def monitor_folder(folder_path, original_hashes):
    print("\nMonitoring files...")
    print("Press Enter to check again\n")

    while True:
        input()

        current_hashes = store_hashes(folder_path)

        # Check modified files
        for file, old_hash in original_hashes.items():
            if file not in current_hashes:
                print(f"File deleted: {file}")
            elif current_hashes[file] != old_hash:
                print(f"File modified: {file}")
            else:
                print(f"No change: {file}")

        # Check new files
        for file in current_hashes:
            if file not in original_hashes:
                print(f"New file detected: {file}")

        original_hashes = current_hashes


if __name__ == "__main__":
    folder = input("Enter folder path to monitor: ")

    if not os.path.exists(folder):
        print("Folder does not exist!")
        exit()

    print("\nCalculating original hashes...")
    original_hashes = store_hashes(folder)

    monitor_folder(folder, original_hashes)