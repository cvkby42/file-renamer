import os, sys

def main():
    if len(sys.argv) < 3:
        print("Usage: python renamer.py <dir> <prefix>")
        return
    d, prefix = sys.argv[1], sys.argv[2]
    i = 1
    for name in sorted(os.listdir(d)):
        p = os.path.join(d, name)
        if os.path.isfile(p):
            root, ext = os.path.splitext(name)
            new = f"{prefix}_{i:03d}{ext}"
            os.rename(p, os.path.join(d, new))
            i += 1
    print("Done.")

if __name__ == "__main__":
    main()
