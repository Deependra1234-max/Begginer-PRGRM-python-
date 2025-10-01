num_pad=((1,2,3),
         (4,5,6),
         (7,8,9),
         ("*",0,"#"))
for rows in num_pad:
    for dial in rows:
        print(dial,end=" ")

    print()