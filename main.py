import os

# Sick-day excuse: the body unionized, pajamas on the picket line.
LINE = (
    "I tried to get dressed and my body unionized; the pajamas are picketing "
    "and management (me) has caved."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
