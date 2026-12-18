# Kitchen Perfumery entry: a Black Opium-inspired recipe, written to
# /output/entry.txt. Method: an exact 30.00g bottle, ingredients in
# base-to-top order so a beginner weighs the lasting notes first.
# Revision 1: candidate recipe from the build brief, all eight public
# notes present, grams summing to exactly 30.00g.
# Revision 2: local run verified 774 characters, inside the 1,000 cap;
# the assert below guards that cap against future edits.
import os

RECIPE = (
    "Black Opium-inspired 30g kitchen perfume (original, not the formula)\n"
    "Perfumer's alcohol 24.75g; distilled water 1.50g.\n"
    "Top: pear accord 0.30g, pink pepper oil 0.15g.\n"
    "Heart: black coffee absolute 0.60g, jasmine absolute 0.45g, "
    "orange blossom absolute 0.45g.\n"
    "Base: vanilla absolute 1.05g, patchouli oil 0.45g, cedarwood oil 0.30g.\n"
    "Weigh on a 0.01g scale into a clean glass bottle: base first, then "
    "heart, then top. Add alcohol, cap and swirl 1 minute; add water last "
    "and shake gently. Macerate 21 days in a dark cupboard, shaking daily "
    "the first week, then rest 2 days and coffee-filter into a spray bottle "
    "if cloudy. Patch-test one drop inside the elbow, wait 24 hours, and "
    "stop if irritated; never exceed each supplier's skin-use limit. "
    "Flammable: keep from flames and eyes."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars, cap 1000"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
