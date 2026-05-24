## Merge Sort
## Created by Kyle Caron

ls = [9, 2, 16, 10, 25, 47]

lssize = 1
while lssize < len(ls):
    newlist = []
    startsort = 0
    
    while startsort < len(ls):

        ahalf = ls[startsort : startsort + lssize]
        bhalf = ls[startsort + lssize : startsort + 2 * lssize]


        merged = []
        a = 0
        b = 0

        while a < len(ahalf) and b < len(bhalf):
            if ahalf[a] <= bhalf[b]:
                merged.append(ahalf[a])
                a += 1
            else:
                merged.append(bhalf[b])
                b += 1
        while a < len(ahalf):
                merged.append(ahalf[a])
                a += 1
        while b < len(bhalf):
                merged.append(bhalf[b])
                b += 1

        newlist.extend(merged)
        startsort += 2 * lssize
    ls = newlist
    lssize *= 2

print(ls)

    


