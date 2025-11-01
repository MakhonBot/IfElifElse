friends = ["Samarah", "Sahla", "Subhana", "Lamia", "Raidah", "Rushan"]

print("Hello! I'd like to introduce all my friends to you with a list ☺")
print("Length of list:", len(friends))
print("Bestest friend: ", friends[0])
print("Roblox + Silly friend: ", friends[-1])
print(friends)

new = input("Would you like to add a new friend to this? Enter their name!")
                
friends.append(new)
print("Updated list: ", friends)

print("Er..- This is supposed to be full of my friends--not yours! REMOVING THAT!")
friends.remove(new)
print("Updated list: ", friends)

friends.sort()
print("Sorted list: ", friends)