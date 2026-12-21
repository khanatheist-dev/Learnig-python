'''5 + 8 + 13 + 20 + 29 + ........upto 79 terms'''
cd = [3]
cd_initial = 3
for d in range(11):
    cd_initial += 2
    cd.append(cd_initial)
sequence_list = [5]
first_term = 5
for i in cd:
    first_term += i
    sequence_list.append(first_term)
print(cd)
print(sequence_list)
print(sum(sequence_list))

