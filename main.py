print("    Welcome to Holiday Planner!     ")
 
print("Step 1: Pick your holiday type")
print("  1 - city break")
print("  2 - outdoor adventure")
print("  3 - coastal retreat")
print("  4 - cultural exploration")

 
choice = int(input("Enter 1 or 2 or 3 or 4: "))
 
if choice == 1:
    
    print("Step 2: Pick your city break activity")
    print("  1 - Shopping")
    print("  2 - Sightseeing")
    
 
    city_break = int(input("Enter 1 or 2: "))
    
 
    if city_break == 1:
        print("You picked  : Shopping")
        print("Best for    : Buying souvenirs and gifts")
        print("Best time   : Morning")
        print("Remember    : Carry a shopping bag")
    else:
        print("You picked  : Sightseeing")
        print("Best for    : Exploring the city")
        print("Best time   : Afternoon")
        print("Remember    : Carry a camera")
 
elif choice == 2:
    print("Step 2: Pick your outdoor adventure activity")
    print("  1 - Hiking")
    print("  2 - cycling")
    
 
    outdoor_activity = int(input("Enter 1 or 2: "))
    print()
 
    if outdoor_activity == 1:
        print("You picked  : Hiking")
        print("Best time  : early morning")
        print("Best for    : Exploring trails")
        print("Remember    : Wear comfortable shoes")
    else:
        print("You picked  : cycling")
        print("Best time  : late afternoon")
        print("Best for    : Exploring scenic routes")
        print("Remember    : Carry a helmet and water bottle")
elif choice == 3:
    print("Step 2: Pick your coastal retreat activity")
    print("  1 - Beach lounging")
    print("  2 - Boating and sailing")
    
 
    coastal_activity = int(input("Enter 1 or 2: "))
    print()
 
    if coastal_activity == 1:
        print("You picked  : Beach lounging")
        print("Best time  : Midday")
        print("Best for    : Relaxing and sunbathing")
        print("Remember    : Bring sunscreen and a towel")
    else:
        print("You picked  : Boating and sailing")
        print("Best time  : Sunrise")
        print("Best for    : Adventure and fun in the water")
        print("Remember    : Wear a life jacket and follow safety guidelines")

elif choice == 4:
    print("Step 2: Pick your cultural exploration activity")
    print("  1 - Museums")
    print("  2 - Painting and sketching")
    
 
    cultural_activity = int(input("Enter 1 or 2: "))
    print()
 
    if cultural_activity == 1:
        print("You picked  : Museums")
        print("Best time  : Morning")
        print("Best for    : Learning about art and history")
        print("Remember    : Bring a camera and a notebook")
    else:
        print("You picked  : painting and sketching")
        print("Best time  : Afternoon")
        print("Best for    : seeing and capturing the beauty of your surroundings")
        print("Remember    : bring your camera and history book")

 
else:
    print("That was not a valid choice.")
    print("Please enter 1 for City Break or 2 for Outdoor Adventure")


 
print("====================================")
print("   Your holiday plan is ready!      ")
print("   Enjoy your trip!                 ")
print("====================================")
