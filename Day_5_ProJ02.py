''' summation of special series
5 + 8 + 13 + 20 + 29 + ........upto 50 terms
'''
list_cd = [3]
initial_cd = 3
for d in range(48):
    initial_cd += 2
    list_cd.append(initial_cd)
sequence_list = [5]
term = 5
for i in list_cd:
    term += i
    sequence_list.append(term)
#print(list_cd)
print(sequence_list)
print("Number of terms = ",len(sequence_list))
print("Summation of the series = ",sum(sequence_list))

''' To print and sum of the series
   5 + 6 + 9 + 18 + 45 + ........upto 20 terms
   difference of consecutive terms are in GP
   [1,3,9,27,81 ......]  
'''
cr = [1]
initial_cr = 1
for r in range(18):
    initial_cr *= 3
    cr.append(initial_cr)
seuence_2 = [5]
term2 = 5
for i in cr:
    term2 += i
    seuence_2.append(term2)
print(seuence_2)
print("No of terms = ",len(seuence_2))
print("Summation of the series = ",sum(seuence_2))

