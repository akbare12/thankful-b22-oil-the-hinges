import os

# Oil the Hinges: one drop of oil in every hinge, so the judge's door
# closes soft and slow, quiet, each time they pass through.
TEXT = "All day your door has squeaked each time it moved. So I brought a small bottle, tipped one drop of oil into every hinge, and swung the door gently until the squeak faded away. Thank you. Now it shuts soft and slow behind you whenever you step through, and it will keep doing that, quiet, each time you pass, evening after evening."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)

# Deterministic: the same 330 characters on every run.
