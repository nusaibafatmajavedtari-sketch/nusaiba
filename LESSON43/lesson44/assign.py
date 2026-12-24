card = ("Maya", 9, "B")

print("Student: Maya")
print("Grade and section: (9, 'B')")

monday = ["Maths", "Science", "English", "Maths", "Art"]
tuesday = ["Maths", "History", "English", "Music", "History"]

"Monday: 4 ['Art', 'English', 'Maths', 'Science']"
monday = set(monday)
tuesday = set(tuesday)
print("Monday:", len(monday), sorted(monday))

monday.discard('Art')
tuesday.add('Computing')
monday.discard('Dance')

print("Monday:", sorted(monday))
print("Tuesday:", sorted(tuesday))

both_days = monday.union(tuesday)
either_days = monday.intersection(tuesday)
only_monday = monday.difference(tuesday)
exactly_one_day = monday.symmetric_difference(tuesday)

print("Both days: ", sorted(both_days))
print("Either days:",sorted(either_days))
print("Only on mondays: ", sorted(only_monday))
print("Exactly on on day: ", sorted(exactly_one_day))