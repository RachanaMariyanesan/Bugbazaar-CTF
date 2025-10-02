import tarfile
import os

base_path = r"C:\Users\HP\OneDrive\Documents\BugBazaar"
output_path = os.path.join(base_path, "bugbazaar_ctf.tar")

items = [
    "docker-compose.yml", "webapp", "Readme.md", "src", "BugBazaarBanner.png",
    "bugdb.env", "config.php", "Docker.dockerignore", "Dockerfile.mysql",
    "Dockerfile", "index.php", "init.sql", "metadata.txt", "readme.pdf",
    "test.php", "walkthrough.md", "walkthrough.pdf"
]

with tarfile.open(output_path, "w") as tar:
    for item in items:
        full_path = os.path.join(base_path, item)
        if os.path.exists(full_path):
            tar.add(full_path, arcname=item)
        else:
            print(f"⚠️ Skipping missing file: {item}")
