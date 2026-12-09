import os

# One instant noodle pack, one genius upgrade: fry the seasoning sachet
# itself in chilli oil with smashed garlic before it ever meets the water.
# The trick transforms the packet's own flavour base — blooming the dry
# spices in hot oil — instead of piling toppings on top of plain noodles.
# Single sentence, 1-180 chars, written to $MAKEFUN_OUTPUT_DIR/entry.txt.
ENTRY = (
    "Fry the seasoning sachet in chilli oil with smashed garlic until it "
    "crackles, then stir it through the noodles so every strand glistens, "
    "smoky, garlicky and slick with heat."
)

out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
print(f"chars: {len(ENTRY)}")
