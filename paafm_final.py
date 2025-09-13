#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import csv
from pathlib import Path

# Γράμματα (14 κοινά) με τιμές 10..23
LETTER_ALPHABET = ['A','B','E','Z','H','I','K','M','N','O','P','T','Y','X']
VAL = {ch: 10+i for i, ch in enumerate(LETTER_ALPHABET)}

# Αριθμοί 0–9 με την τιμή τους
for d in range(10):
    VAL[str(d)] = d

# L3: μόνο γράμματα (αντιστροφή υπολοίπου mod 14 → γράμμα)
MOD_TO_LETTER = {(v % 14): ch for ch, v in VAL.items() if ch in LETTER_ALPHABET}

def _double_with_rule(v: int) -> int:
    dv = v * 2
    return dv - 23 if dv > 23 else dv

def _compute_sum(triple: str, afm: str) -> int:
    values = [VAL[c] for c in triple] + [int(d) for d in afm]
    total = 0
    for pos, v in enumerate(values, start=1):
        total += _double_with_rule(v) if pos % 2 == 0 else v
    return total

def _base_sum_without_L3(l1: str, l2: str, afm: str) -> int:
    total = 0
    for pos in range(1, 13):
        if pos == 3:
            continue
        if   pos == 1: v = VAL[l1]
        elif pos == 2: v = VAL[l2]
        else:          v = int(afm[pos - 4])  # pos 4..12 -> afm[0..8]
        total += _double_with_rule(v) if pos % 2 == 0 else v
    return total

def compute_L3(l1: str, l2: str, afm: str) -> str:
    base = _base_sum_without_L3(l1, l2, afm)
    residue = (10 - (base % 14)) % 14
    return MOD_TO_LETTER[residue]

def brute_force_all(afm: str, symbols_for_L1L2):
    rows = []
    for l1 in symbols_for_L1L2:
        for l2 in symbols_for_L1L2:
            l3 = compute_L3(l1, l2, afm)
            triple = f"{l1}{l2}{l3}"
            # Απλή επιβεβαίωση ορθότητας:
            assert _compute_sum(triple, afm) % 14 == 10
            pa = triple + afm
            rows.append((l1, l2, l3, pa))
    return rows

def main():
    afm = input("Δώσε ΑΦΜ (9 ψηφία): ").strip()
    if not (len(afm) == 9 and afm.isdigit()):
        raise SystemExit("Σφάλμα: πρέπει να δώσεις ακριβώς 9 ψηφία.")

    print("\nΕπέλεξε mode για L1 & L2:")
    print("  1) Μόνο γράμματα (14x14 = 196)")
    print("  2) Γράμματα + ψηφία (24x24 = 576)")
    mode = input("Επιλογή (1/2): ").strip()

    if mode == "1":
        symbols = LETTER_ALPHABET
        expected = 14*14
        mode_tag = "letters"
    elif mode == "2":
        symbols = LETTER_ALPHABET + [str(d) for d in range(10)]
        expected = 24*24
        mode_tag = "letters_digits"
    else:
        print("Μη έγκυρη επιλογή. Προεπιλογή: 2 (Γράμματα+ψηφία).")
        symbols = LETTER_ALPHABET + [str(d) for d in range(10)]
        expected = 24*24
        mode_tag = "letters_digits"

    rows = brute_force_all(afm, symbols)

    out_path = Path(f"pa_{afm}_{mode_tag}.csv")
    with out_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["L1", "L2", "L3", "PA"])
        w.writerows(rows)

    print(f"\nΈγραψα {len(rows)} γραμμές στο '{out_path}'. (αναμενόμενο ~ {expected})")

if __name__ == "__main__":
    main()