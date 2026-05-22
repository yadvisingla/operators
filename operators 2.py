Amount = int(input("Enter the amount: "))

Note_1 = Amount//100
Amount = Amount%100

Note_2 = Amount//50
Amount = Amount%50

Note_3 = Amount//10
Amount = Amount%10

Note_4 = Amount//5
Amount = Amount%5

Note_5 = Amount//2
Amount = Amount%2

Note_6 = Amount//1


print("Number of 100 rupee notes:", Note_1)
print("Number of 50 rupee notes:", Note_2)
print("Number of 10 rupee notes:", Note_3)
print("Number of 5 rupee notes:", Note_4)
print("Number of 2 rupee coins:", Note_5)
print("Number of 1 rupee coins:",Note_6)