#!/usr/bin/env python3
"""Simple packaging script for GitHub Actions."""
import sys
import zipfile
from pathlib import Path

def package_skill(skill_path: str):
    skill_dir = Path(skill_path)
    output_file = skill_dir.parent / f"{skill_dir.name}.skill"
    
    with zipfile.ZipFile(output_file, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for file in skill_dir.rglob('*'):
            if file.is_file() and '.git' not in file.parts:
                arcname = file.relative_to(skill_dir.parent)
                zipf.write(file, arcname)
    
    print(f"✅ Packaged to {output_file}")

if __name__ == '__main__':
    package_skill(sys.argv[1])
