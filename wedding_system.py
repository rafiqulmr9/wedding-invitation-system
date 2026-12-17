
# ==========================================
# PYTHON MISSION 02: WEDDING INVITATION SYSTEM
# ==========================================

# Step 1: Create Guest Lists

boropokkho = [
    "Rahim chacha",
    "Karim mama",
    "Sumi khala",
    "Jamal bai",
    "Rahim chacha",
    "Nasir sir"
]

konopokkho = [
    "Sumi khala",
    "Nasir sir",
    "Rubi apa",
    "Tanvir",
    "Rubi apa"
]

# Step 2: Hall Information (Tuple)

hall = ("Shapla community centre", 25)

# Tuple immutable (Never change)


# Step 3: Function to Find Duplicates

def find_duplicates(lst):

    seen = set()
    duplicates = set()

    for name in lst:

        if name in seen:
            duplicates.add(name)

        else:
            seen.add(name)

    return duplicates

# Step 4: Function to Remove Duplicates

def clean(lst):

    unique_names = list(set(lst))

    unique_names.sort()

    return unique_names

# Step 5: Find Duplicates

bor_duplicates = find_duplicates(boropokkho)
kon_duplicates = find_duplicates(konopokkho)

# Step 6: Clean Guest Lists

bor_clean = clean(boropokkho)
kon_clean = clean(konopokkho)

# Step 7: Convert Lists into Sets

bor_set = set(bor_clean)
kon_set = set(kon_clean)

# Step 8: Set Operations

# Union: Both sides combined
all_guests = bor_set | kon_set

# Intersection: Common relatives
common_guests = bor_set & kon_set

# Difference: Only Boropokkho
only_bor = bor_set - kon_set

# Difference: Only Konopokkho
only_kon = kon_set - bor_set

# Step 9: Count Total Cards

total_cards = len(all_guests)

# Step 10: Function to Calculate Guests

def total_guests(cards, per_card=4):

    guests = cards * per_card

    return guests

# Default: 4 people per card
guests = total_guests(total_cards)

# Step 11: Tuple Unpacking

name, capacity = hall

# Step 12: Hall Capacity Check

if guests > capacity:

    extra = guests - capacity

    hall_message = f"{name}-এ {extra} jon beshi hoye jasse "

else:

    empty_seats = capacity - guests

    hall_message = f"{empty_seats}seat khali thakbe "

# Step 13: Food Cost Calculation

food_price = 350

total_food_cost = guests * food_price

# Step 14: Final Report

print("\n======================================")
print("       WEDDING INVITATION REPORT")
print("======================================")

print("\n--- Duplicate Names ---")

print("Boropokkho Duplicate:", bor_duplicates)
print("Konopokkho Duplicate:", kon_duplicates)

print("\n--- Guest Information ---")

print("Boropokkho Unique Guests:", bor_clean)
print("Konopokkho Unique Guests:", kon_clean)

print("Total Cards Needed:", total_cards, "টি")

print("\n--- Set Operations ---")

print(" Common relatives:", sorted(common_guests))
print("only Boropokkho:", sorted(only_bor))
print("only Konopokkho:", sorted(only_kon))

print("\n--- Hall Information ---")

print("hall name:", name)
print("hall Capacity:", capacity)
print("total guests:", guests)
print(hall_message)

print("\n--- Food Cost ---")

print("per person cost: TK", food_price)
print("total food cost: TK", f"{total_food_cost:,}")

print("\n======================================")
print("          REPORT COMPLETE")
print("======================================")

# Step 15: Custom Test (3 People Per Card)

custom_guests = total_guests(total_cards, per_card=3)

custom_cost = custom_guests * food_price

print("\n--- Custom Test: 3 People Per Card ---")

print("total cards:", total_cards)
print("total guests:", custom_guests)

if custom_guests > capacity:

    print("extra guests:", custom_guests - capacity)

else:

    print("empty seats:", capacity - custom_guests, "persons")

print("total food cost: TK", f"{custom_cost:,}")
