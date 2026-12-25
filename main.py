#!/usr/bin/env python3
"""One Bowl, Five Minutes: Best High-Protein Snack (make.fun, final iteration).

Writes ONE vivid plain-text recipe line (1-180 chars) to entry.txt.

Round 2 placed 48/2264 with a jalapeno-popper rotisserie chicken bowl
(43g / 3 min): a named-dish hook, exact quantities, no-prep proof and a
molten/crunch contrast carried it close to the paid places, but the
chicken-cheese microwave lane is crowded and its flavour stack was too
thin to beat the top 10.  This final iteration keeps the winning
structure (named dish, exact quantities, no-prep proof, protein rounded
DOWN from the quantities) and moves the dish itself to a lane with a
deeper flavour stack and more texture/temperature contrast.

Method: a pool of genuinely different candidate bowls is scored by a
pairwise tournament that mimics the published judge brief, in order:
  1. on-subject: vivid 5-minute high-protein bowl, everyday ingredients
  2. tastiest / best-flavoured (weighted most)
  3. genuinely five minutes (steps must sum inside the claim)
  4. simple, real, everyday ingredients
  5. craving appeal
The round-2 baseline (summarised from its reported hook, 43g / 3 min,
scored generously) is included in the pool and must lose head-to-head
to the winner, or the program refuses to write an entry.
"""

import os
import sys
from dataclasses import dataclass, field


@dataclass
class Candidate:
    name: str
    line: str
    protein_claim_g: int
    # (ingredient, protein grams) -- claim must be <= floor of the sum,
    # so the headline number is always rounded down, never inflated.
    protein_calc: list
    minutes: float
    flavour_layers: tuple   # distinct tastes a judge can name
    textures: tuple         # distinct textures in the bowl
    temp_contrast: bool     # hot/cool contrast in one bowl
    everyday: float         # 0-10, anyone already has these at home
    craving: float          # 0-10
    hook: float             # 0-10, named-dish recognition
    penalties: dict = field(default_factory=dict)  # label -> points off

    @property
    def protein_sum(self) -> float:
        return sum(g for _, g in self.protein_calc)


# ---------------------------------------------------------------- pool
# Every candidate is a different dish/lane, not a variation of one idea.
# Protein figures are conservative label values for the stated quantity.
CANDIDATES = [
    Candidate(
        name="smoky loaded nacho bowl",
        line=("Smoky loaded nacho bowl (40g/2min): microwave 1\u00bc cups canned "
              "turkey chili + 1oz cheddar 90s over tortilla chips till molten; "
              "top \u00bd cup Greek yogurt, salsa, jalape\u00f1os & lettuce."),
        protein_claim_g=40,
        protein_calc=[("canned turkey chili 1.25 cups", 21.2),
                      ("cheddar 1oz", 7.0),
                      ("Greek yogurt 0.5 cup", 11.0),
                      ("tortilla chips", 2.0)],
        minutes=2,
        flavour_layers=("smoky spiced chili", "molten cheddar",
                        "salty corn chips", "cool tangy yogurt",
                        "bright salsa acidity", "jalapeno heat",
                        "fresh lettuce"),
        textures=("chip crunch", "molten cheese", "creamy yogurt",
                  "crisp lettuce"),
        temp_contrast=True,   # hot molten chili/cheese vs cool yogurt/lettuce
        everyday=9.0, craving=10.0, hook=9.0,
        penalties={"cheese/jalapeno lane echo": 0.5},
    ),
    Candidate(
        name="philly cheesesteak bowl",
        line=("4-min Philly cheesesteak bowl (40g): sizzle 1 cup frozen "
              "peppers/onions 3 min, toss in 6 oz deli roast beef 1 min, "
              "melt 2 provolone slices, finish mustard + pickled peppers."),
        protein_claim_g=40,
        protein_calc=[("deli roast beef 6oz", 32.0),
                      ("provolone 2 slices", 10.0)],
        minutes=4,
        flavour_layers=("savoury roast beef", "sweet peppers/onions",
                        "molten provolone", "mustard tang",
                        "pickled pepper bite"),
        textures=("tender beef", "soft peppers", "molten cheese"),
        temp_contrast=False,
        everyday=7.5, craving=9.0, hook=9.0,
        penalties={"deli beef + frozen veg not in every fridge": 0.5},
    ),
    Candidate(
        name="chopped italian sub bowl",
        line=("3-min chopped Italian sub bowl (42g, no cooking): toss 4 oz "
              "deli turkey, 2 oz salami, 1 oz provolone, 1/2 cup chickpeas "
              "& bagged romaine with banana peppers + Italian dressing."),
        protein_claim_g=42,
        protein_calc=[("deli turkey 4oz", 18.0), ("salami 2oz", 10.0),
                      ("provolone 1oz", 7.0), ("chickpeas 0.5 cup", 7.5)],
        minutes=3,
        flavour_layers=("salty salami", "mild turkey", "provolone",
                        "banana-pepper tang", "herby Italian dressing",
                        "fresh romaine"),
        textures=("crisp romaine", "chewy salami", "creamy chickpeas"),
        temp_contrast=False,
        everyday=8.0, craving=8.5, hook=8.5,
        penalties={"many ingredients to have on hand": 0.5},
    ),
    Candidate(
        name="garlic-butter shrimp bowl",
        line=("Garlic-butter shrimp bowl (44g/4min): thaw 5oz cooked frozen "
              "shrimp 3 min in warm water; toss with \u00be cup microwaved "
              "edamame, butter, lemon, parmesan, chili & crushed crackers."),
        protein_claim_g=44,
        protein_calc=[("cooked shrimp 5oz", 30.0),
                      ("edamame 0.75 cup", 13.0), ("parmesan", 2.0)],
        minutes=4,
        flavour_layers=("garlic butter", "lemon brightness", "parmesan",
                        "chili heat", "sweet shrimp", "edamame"),
        textures=("snappy shrimp", "edamame pop", "cracker crunch"),
        temp_contrast=False,
        everyday=6.0, craving=8.0, hook=8.0,
        penalties={"shrimp/edamame pricier, less universal": 1.0},
    ),
    Candidate(
        name="thai peanut chicken crunch bowl",
        line=("Thai peanut-chicken crunch bowl, 40g in 3 min: shred 5 oz warm "
              "rotisserie chicken, toss in peanut-honey-lime-chili sauce, "
              "top cucumber, shredded carrot & crushed peanuts."),
        protein_claim_g=40,
        protein_calc=[("rotisserie chicken 5oz", 33.0),
                      ("peanut butter 2 Tbsp in sauce", 8.0),
                      ("crushed peanuts", 2.0)],
        minutes=3,
        flavour_layers=("peanut richness", "honey sweetness", "lime tang",
                        "chili heat", "warm chicken", "fresh cucumber/carrot"),
        textures=("tender chicken", "crisp vegetables", "peanut crunch"),
        temp_contrast=True,
        everyday=8.0, craving=8.5, hook=8.0,
        penalties={"chicken lane again": 0.5},
    ),
    Candidate(
        name="breakfast burrito bowl",
        line=("Breakfast burrito bowl (38g/3min): microwave 3 eggs + \u00bd cup "
              "black beans 90s; top 1oz melted cheddar, salsa, avocado & "
              "\u00bc cup Greek yogurt\u2014fluffy, creamy, tangy."),
        protein_claim_g=38,
        protein_calc=[("eggs x3", 18.0), ("black beans 0.5 cup", 7.5),
                      ("cheddar 1oz", 7.0), ("Greek yogurt 0.25 cup", 6.0)],
        minutes=3,
        flavour_layers=("fluffy eggs", "earthy beans", "cheddar",
                        "salsa tang", "avocado richness"),
        textures=("fluffy egg", "creamy avocado/yogurt", "soft beans"),
        temp_contrast=True,
        everyday=8.5, craving=8.0, hook=8.0,
        penalties={"egg lane crowded": 0.5},
    ),
    Candidate(
        name="pizza melt bowl",
        line=("Pizza melt bowl (37g/2min): microwave 1 cup cottage cheese, "
              "\u2153 cup marinara & 6 pepperoni slices 90s; melt 1oz mozzarella "
              "over, finish Italian seasoning & chili flakes."),
        protein_claim_g=37,
        protein_calc=[("cottage cheese 1 cup", 24.0),
                      ("mozzarella 1oz", 7.0), ("pepperoni 6 slices", 6.0)],
        minutes=2,
        flavour_layers=("tomato marinara", "pepperoni spice", "mozzarella",
                        "Italian herbs", "chili flakes"),
        textures=("molten cheese", "soft curds"),
        temp_contrast=False,
        everyday=8.0, craving=9.0, hook=9.0,
        penalties={"cottage-cheese lane crowded, can go watery": 1.0},
    ),
    Candidate(
        name="spicy salmon poke bowl",
        line=("Spicy salmon poke bowl (40g/3min): microwave 1 cup rice 90s; "
              "top 5oz canned salmon, \u00bd cup edamame, cucumber, "
              "sriracha-mayo, soy sauce & sesame seeds."),
        protein_claim_g=40,
        protein_calc=[("rice 1 cup", 4.0), ("canned salmon 5oz", 28.0),
                      ("edamame 0.5 cup", 9.0)],
        minutes=3,
        flavour_layers=("rich salmon", "spicy mayo", "soy salt",
                        "sesame", "fresh cucumber"),
        textures=("flaky salmon", "edamame pop", "crisp cucumber"),
        temp_contrast=True,
        everyday=6.5, craving=8.5, hook=8.5,
        penalties={"canned salmon/sriracha-mayo less universal": 0.5},
    ),
    Candidate(
        name="reuben melt bowl",
        line=("Reuben melt bowl (40g/2min): microwave 6oz deli corned beef "
              "+ \u00bd cup sauerkraut 90s; melt 2 Swiss slices over, finish "
              "ketchup-mayo & crushed rye chips."),
        protein_claim_g=40,
        protein_calc=[("deli corned beef 6oz", 30.0),
                      ("Swiss 2 slices", 11.0)],
        minutes=2,
        flavour_layers=("salty corned beef", "tangy sauerkraut",
                        "molten Swiss", "sweet ketchup-mayo"),
        textures=("tender beef", "molten cheese", "rye-chip crunch"),
        temp_contrast=False,
        everyday=6.5, craving=8.0, hook=8.5,
        penalties={"corned beef/sauerkraut/rye chips niche": 1.0},
    ),
    Candidate(
        name="peanut-chili noodle bowl",
        line=("Peanut-chili noodle bowl (31g/4min): microwave instant ramen "
              "3 min, drain; toss with 2 Tbsp peanut butter, soy, hot sauce, "
              "1 egg & \u00bd cup edamame, top cucumber."),
        protein_claim_g=31,
        protein_calc=[("instant ramen", 8.0), ("peanut butter 2 Tbsp", 8.0),
                      ("egg", 6.0), ("edamame 0.5 cup", 9.0)],
        minutes=4,
        flavour_layers=("peanut sauce", "soy salt", "hot sauce",
                        "rich egg", "fresh cucumber"),
        textures=("springy noodles", "creamy sauce", "crisp cucumber"),
        temp_contrast=False,
        everyday=8.5, craving=9.0, hook=8.0,
        penalties={"egg cooking step unexplained, weakest protein": 1.5},
    ),
]

# Round-2 entry, summarised from its reported hook (43g / 3 min) and
# scored generously: it is the bar the final iteration must clear.
BASELINE = Candidate(
    name="BASELINE round2 jalapeno-popper chicken bowl",
    line=("Jalape\u00f1o-popper rotisserie chicken bowl (43g/3min): microwave "
          "shredded rotisserie chicken with cream cheese, cheddar & pickled "
          "jalape\u00f1os till molten; top crushed crackers."),
    protein_claim_g=43,
    protein_calc=[("reported round-2 claim", 43.0)],
    minutes=3,
    flavour_layers=("savoury chicken", "cream-cheese tang",
                    "cheddar", "jalapeno heat"),
    textures=("molten cheese", "cracker crunch"),
    temp_contrast=False,
    everyday=8.5, craving=8.0, hook=9.0,
    penalties={"crowded chicken-cheese microwave lane": 0.5},
)


# ------------------------------------------------------------- scoring
def score(c: Candidate) -> float:
    """Judge-brief weighting: flavour first, then speed, everyday
    ingredients and craving; protein adequacy counts but a bigger
    number alone never outranks a tastier bowl."""
    flavour = (c.hook * 1.2
               + len(c.flavour_layers) * 1.5
               + len(c.textures) * 1.0
               + (1.5 if c.temp_contrast else 0.0))
    speed = max(0.0, 6.0 - c.minutes) * 1.2
    everyday = c.everyday * 1.0
    craving = c.craving * 1.2
    protein = min(c.protein_claim_g, 45) * 0.25
    penalty = sum(c.penalties.values())
    return flavour + speed + everyday + craving + protein - penalty


def pairwise(a: Candidate, b: Candidate):
    """One judge call: returns (winner, margin 1-5 like the house judge)."""
    diff = score(a) - score(b)
    if diff == 0:
        return None, 0
    margin = min(5, max(1, round(abs(diff) / 3)))
    return (a if diff > 0 else b), margin


def tournament(pool):
    """Round-robin: every pair judged once; rank by wins, then score."""
    wins = {c.name: 0 for c in pool}
    for i, a in enumerate(pool):
        for b in pool[i + 1:]:
            winner, _ = pairwise(a, b)
            if winner is not None:
                wins[winner.name] += 1
    ranked = sorted(pool, key=lambda c: (wins[c.name], score(c)),
                    reverse=True)
    return ranked, wins


# ---------------------------------------------------------------- gate
def check(c: Candidate) -> None:
    """Hard gate, mirroring the house gate plus honesty checks."""
    line = c.line
    assert "\n" not in line and "\r" not in line, f"{c.name}: not one line"
    assert 1 <= len(line) <= 180, f"{c.name}: {len(line)} chars, cap is 180"
    assert line.strip(), f"{c.name}: blank"
    assert c.minutes <= 5, f"{c.name}: over five minutes"
    assert c.protein_claim_g <= int(c.protein_sum), (
        f"{c.name}: claim {c.protein_claim_g}g exceeds quantities "
        f"({c.protein_sum:.1f}g) -- protein must round down")


def main() -> int:
    pool = CANDIDATES + [BASELINE]
    for c in pool:
        check(c)

    ranked, wins = tournament(pool)
    print("Pairwise tournament (judge brief: flavour > speed > everyday "
          "> craving):")
    for place, c in enumerate(ranked, 1):
        print(f"  {place:2d}. {c.name:<48s} wins={wins[c.name]:2d} "
              f"score={score(c):5.1f} {c.protein_claim_g}g/{c.minutes:g}min "
              f"{len(c.line)} chars")

    winner = ranked[0]
    assert winner is not BASELINE, "baseline won the tournament"

    head, margin = pairwise(winner, BASELINE)
    print(f"\nHead-to-head vs round-2 baseline: {winner.name} "
          f"{score(winner):.1f} vs {score(BASELINE):.1f} "
          f"(judge margin {margin}/5)")
    assert head is winner and margin >= 2, (
        "winner must beat the round-2 baseline decisively, "
        "not by a coin flip")
    print("Why it wins: "
          f"{len(winner.flavour_layers)} flavour layers vs "
          f"{len(BASELINE.flavour_layers)}, "
          f"{len(winner.textures)} textures vs {len(BASELINE.textures)}, "
          f"hot/cool contrast={winner.temp_contrast} vs "
          f"{BASELINE.temp_contrast}, {winner.minutes:g} min vs "
          f"{BASELINE.minutes:g} min, craving {winner.craving:g} vs "
          f"{BASELINE.craving:g} -- conceding only "
          f"{BASELINE.protein_claim_g - winner.protein_claim_g}g protein.")
    print("Protein from quantities: " + " + ".join(
        f"{name} {g:g}g" for name, g in winner.protein_calc)
        + f" = {winner.protein_sum:.1f}g, claimed "
          f"{winner.protein_claim_g}g (rounded down).")

    check(winner)
    # Final pre-write guard: re-verify the exact string about to be
    # written (no edge whitespace, still one line within the cap).
    assert winner.line == winner.line.strip(), "entry has edge whitespace"
    assert "\n" not in winner.line and 1 <= len(winner.line) <= 180, (
        f"entry must be one line of 1-180 chars, got {len(winner.line)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(winner.line + "\n")
    print(f"\nWrote {out_path} ({len(winner.line)} chars, one line):")
    print(winner.line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
