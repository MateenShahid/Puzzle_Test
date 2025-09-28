
# Puzzle matrix
puzzle = [
    list("axduryhpspttidt"),
    list("vnxsecaqcuiuozp"),
    list("mergfwozisnlkac"),
    list("vscxsesxoflwzjz"),
    list("vtrpndlpbacheby"),
    list("prekawecrctxnsb"),
    list("fpdmrdlospejaqt"),
    list("whintlyibtcashn"),
    list("latciqnnrilhtyj"),
    list("krrxoifkybwoewa"),
    list("vcpduyzkletnakw"),
    list("iueohknabdotana"),
    list("faqhytjbimymuds"),
    list("vqzfcjieemnkuxl"),
    list("balancewecnuopb"),
]

words = [
    "balance", "bank", "cash", "check", "coin", "credit", "debit",
    "deposit", "dollar", "loan", "money", "paws", "pounce",
    "sunwest", "transfer", "withdraw"
]

ROWS, COLS = len(puzzle), len(puzzle[0])

# Directions (row, col): up, down, left, right, and 4 diagonals
directions = [(-1,0),(1,0),(0,-1),(0,1),(-1,-1),(-1,1),(1,-1),(1,1)]

def search_and_mark(word):
    word = word.lower()
    length = len(word)
    for r in range(ROWS):
        for c in range(COLS):
            for dr, dc in directions:
                rr, cc = r, c
                match = True
                for i in range(length):
                    if not (0 <= rr < ROWS and 0 <= cc < COLS):
                        match = False
                        break
                    if puzzle[rr][cc].lower() != word[i]:
                        match = False
                        break
                    rr += dr
                    cc += dc
                if match: 
                    rr, cc = r, c
                    for i in range(length):
                        puzzle[rr][cc] = puzzle[rr][cc].upper()
                        rr += dr
                        cc += dc
                    return

for w in words:
    search_and_mark(w)

# Print final puzzle
for row in puzzle:
    print(" ".join(row))
