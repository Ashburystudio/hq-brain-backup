import os
import shutil

inbox = r"C:\Users\robdl\Documents\AI Faceless Youtube\bible\style-test\_inbox"
base_out = r"C:\Users\robdl\Documents\AI Faceless Youtube\bible\style-test"

# Best selection for each style/shot (style_code, shot_num) -> (uuid, filename, notes)
# Style codes: A=Ink noir, B=Painted graphic novel, C=Clean line, D=Engraving, E=Screenprint poster, F=Cinematic digital comic
# Shots: 1=Face, 2=Scale, 3=Crowd, 4=Symbol
selection = {
    ('A', 1): ('8fc974a1-ae31-4862-ba9b-55f45abe6290', 'hf_20261118_163058_8fc974a1-ae31-4862-ba9b-55f45abe6290.png', '16:9, latest gen'),
    ('A', 2): ('35bc93e6-f821-4832-89cf-057b0c6c8d82', 'hf_20261118_161111_35bc93e6-f821-4832-89cf-057b0c6c8d82.png', '16:9'),
    ('A', 3): ('15f161fd-61db-43c0-a6d7-77c61fd583a6', 'hf_20261118_161211_15f161fd-61db-43c0-a6d7-77c61fd583a6.png', '16:9'),
    ('A', 4): ('f65968b6-e611-4119-9649-587d520e935a', 'hf_20261118_161112_f65968b6-e611-4119-9649-587d520e935a.png', '16:9'),
    
    ('B', 1): ('e458f72b-4ce2-4e98-87aa-f0c6dda7fb7c', 'hf_20261118_161112_e458f72b-4ce2-4e98-87aa-f0c6dda7fb7c.png', '16:9'),
    ('B', 2): ('d7a6753a-a4ad-4613-84fd-db6d0d41cb2e', 'hf_20261118_161110_d7a6753a-a4ad-4613-84fd-db6d0d41cb2e.png', '16:9'),
    ('B', 3): ('8082548d-c859-4a0a-bb15-dbab3d15a441', 'hf_20261118_161111_8082548d-c859-4a0a-bb15-dbab3d15a441.png', '16:9'),
    ('B', 4): ('aec680c2-7e95-4f3c-91b0-8486278ddccc', 'hf_20261118_164351_aec680c2-7e95-4f3c-91b0-8486278ddccc.png', '16:9'),
    
    ('C', 1): ('e341a97a-aba6-4380-ad3e-3cdbc7d33bbf', 'hf_20261118_161209_e341a97a-aba6-4380-ad3e-3cdbc7d33bbf.png', '16:9'),
    ('C', 2): ('e004cd1e-7eeb-4c03-a9d4-b4bc5ba9a91d', 'hf_20261118_161210_e004cd1e-7eeb-4c03-a9d4-b4bc5ba9a91d.png', '16:9'),
    ('C', 3): ('11131cd6-798f-4658-9a7a-d839daaf1d6b', 'hf_20261118_161112_11131cd6-798f-4658-9a7a-d839daaf1d6b.png', '16:9'),
    ('C', 4): ('ed2d2a8e-1eb3-4fff-8035-41970cffbe55', 'hf_20261118_161113_ed2d2a8e-1eb3-4fff-8035-41970cffbe55.png', '16:9'),
    
    ('D', 1): ('e9eb0b98-95a4-4407-9ee0-437e0a8d7551', 'hf_20261118_155107_e9eb0b98-95a4-4407-9ee0-437e0a8d7551.png', '1024x1024 only'),
    ('D', 2): ('364e6d2a-ca56-4068-aeb6-c28839ebdbac', 'hf_20261118_155106_364e6d2a-ca56-4068-aeb6-c28839ebdbac.png', '16:9'),
    ('D', 3): ('bd50cd31-c40f-4c35-8cd1-99d317f74047', 'hf_20261118_155130_bd50cd31-c40f-4c35-8cd1-99d317f74047.png', '1024x1024 only'),
    ('D', 4): ('30f5dc8d-f1d3-49bd-ad1b-15983aefd34c', 'hf_20261118_155128_30f5dc8d-f1d3-49bd-ad1b-15983aefd34c.png', '1024x1024 only'),
    
    ('E', 1): ('210e9ec2-de56-43af-b64c-fb89ab30bf6a', 'hf_20261118_155127_210e9ec2-de56-43af-b64c-fb89ab30bf6a.png', '1024x1024 only'),
    ('E', 2): ('6074baa6-ffcc-4171-9f8f-8c52540c7d0e', 'hf_20261118_155129_6074baa6-ffcc-4171-9f8f-8c52540c7d0e.png', '1024x1024 only'),
    ('E', 3): ('87c8ffa8-fe18-49ac-8e3b-536426ff9c31', 'hf_20261118_155138_87c8ffa8-fe18-49ac-8e3b-536426ff9c31.png', '16:9'),
    ('E', 4): ('b82f5190-fdca-4330-a3e8-5b3b76d2d88d', 'hf_20261118_155138_b82f5190-fdca-4330-a3e8-5b3b76d2d88d.png', '1024x1024 only'),
    
    ('F', 1): ('16094b2d-8a05-4d95-a6c0-5ebd95039ed6', 'hf_20261118_155156_16094b2d-8a05-4d95-a6c0-5ebd95039ed6.png', '16:9'),
    ('F', 2): ('f0ca060c-991b-4bdc-96e5-fcea2f9e384b', 'hf_20261118_155155_f0ca060c-991b-4bdc-96e5-fcea2f9e384b.png', '1024x1024 only'),
    ('F', 3): ('634d8be2-7881-43bb-967f-7f7b85281608', 'hf_20261118_155225_634d8be2-7881-43bb-967f-7f7b85281608.png', '1024x1024 only'),
    ('F', 4): ('3cb73b54-5f40-4771-8836-f80dd501f8ea', 'hf_20261118_155155_3cb73b54-5f40-4771-8836-f80dd501f8ea.png', '1024x1024 only'),
}

# Unmatched / problematic files
test_images = [
    '29267441-4e38-45d8-95b6-3f2bbc7362a3',  # test image
    '348c8a2b-29b7-4ecc-af60-f9b6a7b6cd3a',  # test image, 1024x1024
    '35891526-5d00-4957-b353-eea8c52bc47f',  # test image, 1024x1024
    'f9e8bfcd-04db-4285-95e7-f5f4f4056c20',  # test image
]

duplicates_not_used = [
    'bd38ec0d-69e0-462c-8d0f-75423d2c442b',  # A1 early gen
    '2a0f2b69-c641-4a4e-ba02-e739741664c9',  # A1 early gen
    'bd64d4b9-7700-44a8-98b8-826b68362b85',  # A1 early gen
    '18fd8299-950c-496b-93c1-ddc14b9844fd',  # A1 early gen
    'deb5dbcd-b212-4084-9af4-e191fee1fdca',  # A1 but 1024x1024
    'e174a09a-015b-44dd-a4e0-2705a3b78cfb',  # A1 but 1024x1024
    '1c8023e3-6eb5-403e-966b-e212de549b9e',  # A1 but 1024x1024
    'eb17d663-a0b7-404f-a3fe-e6381910d3f6',  # A2 but 1024x1024
    'a15a5390-d958-45ae-a8fd-1f1597fb0a1a',  # B1 but 1024x1024
    'bcc4c8dc-9606-479d-bb63-b61ecf5a7af7',  # A3 but 1024x1024
    'cdd4f61c-3fb5-4393-835e-51b9b6620d0f',  # A4 but 1024x1024
    'f59106c9-5085-433f-b873-8e11bac1044c',  # B2 but 1024x1024
    '2d22d606-ad58-4784-a75b-d3574a299bea',  # B3 but 1024x1024
    'cfe0d192-e8f6-4d2f-b3fc-8e821dc66e53',  # B4 but 1024x1024
    '84a760ac-2e56-4121-ba3f-2f804dc8ff31',  # C2 but 1024x1024
    '861d8ce0-fed6-4b8a-9ad4-d59948d8560c',  # C3 but 1024x1024
    'b3e2c0b5-0dad-4472-9d46-31ad3e486ef3',  # C1 but 1024x1024
    'e69f701a-6010-4acc-974b-db5497b6f121',  # C4 but 1024x1024
    'da118a5a-2c8b-408f-a760-d7f914a60eca',  # A2 duplicate
    '0dd94028-4764-43d8-9ed2-9c3e9e3d890e',  # A3 duplicate
    '40398ad7-5b2a-4c8c-b034-9640363ca692',  # C2 duplicate
    '7f8fe516-5ee2-4758-afe1-e9bd289ec647',  # C3 duplicate
    'e0de3cac-07a6-4839-8c5a-e9980b66dac7',  # C4 duplicate
    '1575a5c3-c8fe-4d39-89f0-66b0dfff01d8',  # A2 duplicate
    '419602df-e1ca-4f1c-b387-5c903d5f8166',  # C1 duplicate
    '183eb0e7-2d7a-46ac-93f9-402f7dc50e46',  # B2 duplicate
    'c8c24a7e-1554-4e5c-97ae-be0b797ff4e8',  # B3 duplicate
    'b7e14917-fc42-4c90-95f8-272d3e6cba0d',  # A1 duplicate
    'c8e26534-0367-495c-9969-831a8d250128',  # C3 duplicate
    'aa700723-84f3-42c9-9697-82a4251cc086',  # A4 duplicate
]

# Copy selected files
print("Copying selected files...")
for (style, shot), (uuid, filename, note) in selection.items():
    src = os.path.join(inbox, filename)
    dst_dir = os.path.join(base_out, style)
    os.makedirs(dst_dir, exist_ok=True)
    dst = os.path.join(dst_dir, f'shot-{shot}.png')
    if os.path.exists(src):
        shutil.copy2(src, dst)
        print(f"  {style}/shot-{shot}.png <- {filename} ({note})")
    else:
        print(f"  MISSING: {src}")

print("\nDone copying.")

# Report summary
print("\n=== SELECTION SUMMARY ===")
for style in ['A','B','C','D','E','F']:
    print(f"\nStyle {style}:")
    for shot in [1,2,3,4]:
        uuid, filename, note = selection[(style, shot)]
        print(f"  Shot {shot}: {filename} ({note})")

print("\n=== UNMATCHED / TEST IMAGES (4) ===")
for u in test_images:
    print(f"  {u}")

print(f"\n=== DUPLICATES NOT USED ({len(duplicates_not_used)}) ===")
for u in duplicates_not_used:
    print(f"  {u}")

print(f"\nTotal inbox files: 58")
print(f"Selected for 24 slots: 24")
print(f"Test/unusable: 4")
print(f"Duplicates not used: {len(duplicates_not_used)}")
print(f"Accounted for: {24 + 4 + len(duplicates_not_used)}")