scores = {"Ananya": 76, "Vikram": 91, "Dev": 64, "Neha": 84}

asc = dict(sorted(scores.items(), key=lambda item: item[1]))
desc = dict(sorted(scores.items(), key=lambda item: item[1], reverse=True))

print("Ascending:", asc)
print("Descending:", desc)

