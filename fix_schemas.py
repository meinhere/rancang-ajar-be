#!/usr/bin/env python3
"""
Script untuk memperbaiki masalah datetime di semua schema files
"""
import glob
import re
import os

def fix_schema_file(filepath):
    """Fix datetime issues in a single schema file"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Skip if already fixed or doesn't have the issue
    if 'from datetime import datetime' in content or 'import datetime' not in content:
        return False
    
    # Replace import statement
    content = re.sub(r'^import datetime$', 'from datetime import datetime\nfrom typing import Optional', content, flags=re.MULTILINE)
    
    # Replace default values in class definitions
    # Pattern: created_at: datetime = datetime.now()
    content = re.sub(
        r'(\s+)(created_at|updated_at): datetime = datetime\.now\(\)',
        r'\1\2: Optional[datetime] = None',
        content
    )
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    return True

def main():
    print("🔧 Memperbaiki masalah datetime di semua schema files...")
    
    schema_files = glob.glob('app/schemas/*.py')
    schema_files = [f for f in schema_files if not f.endswith('__init__.py')]
    
    fixed_count = 0
    for filepath in schema_files:
        try:
            if fix_schema_file(filepath):
                print(f"✅ Fixed: {os.path.basename(filepath)}")
                fixed_count += 1
            else:
                print(f"⏭️  Skipped: {os.path.basename(filepath)}")
        except Exception as e:
            print(f"❌ Error fixing {os.path.basename(filepath)}: {e}")
    
    print(f"\n🎉 Selesai! {fixed_count} file diperbaiki dari {len(schema_files)} file total.")

if __name__ == "__main__":
    main()
