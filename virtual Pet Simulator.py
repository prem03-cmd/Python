import random, os

def mood(h, hp):
    if hp>70: return "😁 Joyful"
    if hp>40: return "😊 Okay"
    return "😢 Sad"

pet = input("Name your pet: ")
hunger, happy = 50, 50
datafile = pet + ".pet"

# Load stats if file exists
if os.path.exists(datafile):
    with open(datafile) as f:
        hunger, happy = map(int, f.read().split(','))

while True:
    if hunger>=100: print(f"{pet} starved! 💀"); break
    if happy<=0: print(f"{pet} ran away! 💔"); break

    print("\n1.Feed 2.Play 3.Status 4.Medicine 5.Save 6.Load 7.Quit")
    c = input("Choose: ")
    if c=='1': hunger=max(0,hunger-18); happy=max(0,happy-7)
    elif c=='2': happy=min(100,happy+18); hunger=min(100,hunger+7)
    elif c=='3': print(f"{pet}: Hunger={hunger}, Happiness={happy}, Mood={mood(hunger,happy)}")
    elif c=='4': happy=min(100,happy+12); print(f"{pet} was cured! 💊")
    elif c=='5': open(datafile,"w").write(f"{hunger},{happy}"); print("Saved!")
    elif c=='6':
        if os.path.exists(datafile):
            with open(datafile) as f: hunger, happy = map(int, f.read().split(','))
            print("Loaded!")
    elif c=='7': break
    else: print("❌ Invalid!"); continue

    # Time passage
    hunger = min(100, hunger+2)
    happy = max(0, happy-2)

    # Random event (30% chance)
    if random.random()<0.3:
        e=random.choice(["snack","toy","sick"])
        if e=="snack": hunger=max(0,hunger-10); print(f"{pet} found a snack! 🍪")
        elif e=="toy": happy=min(100,happy+8); print(f"{pet} got a toy! 🧸")
        elif e=="sick": happy=max(0,happy-10); print(f"Oh no! {pet} is sick! 🤒")

print("Game Over!")
