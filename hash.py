import hashlib
import sys

def hashfile(filename):
    with open(filename) as file:
        text = file.readlines()
        texta = "\0".join(text).encode("utf-8")
        hashedfile = hashlib.sha256(texta)
        hex_digest = hashedfile.hexdigest()
        return hex_digest

if __name__ == "__main__":
    file  = sys.argv[1] if len(sys.argv) >= 2 else sys.exit("Please input a file")
    hash1 = hashfile(file)

    print(hash1)