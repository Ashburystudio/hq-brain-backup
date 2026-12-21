import os
import re

inbox_path = r"C:\Users\robdl\Documents\AI Faceless Youtube\bible\style-test\_inbox"
files = os.listdir(inbox_path)

# Pattern: hf_YYYYMMDD_HHMMSS_UUID.png
pattern = re.compile(r'hf_\d{8}_\d{6}_([a-f0-9-]{36})\.png$')

uuids = []
for f in files:
    if f.endswith('.png'):
        m = pattern.match(f)
        if m:
            uuids.append((f, m.group(1)))

# Sort by timestamp in filename
uuids.sort(key=lambda x: x[0])

print(f"Found {len(uuids)} files with UUIDs:")
for filename, uuid in uuids:
    print(f"{uuid}\t{filename}")

# Save to file for reference
with open(os.path.join(inbox_path, 'uuid_list.txt'), 'w') as out:
    for filename, uuid in uuids:
        out.write(f"{uuid}\t{filename}\n")