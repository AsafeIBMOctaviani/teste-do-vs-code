def find_duplicate(list):
    list_cleared=[]
    for c in list:
        set_clear=set(c)
        list_cleared.append(set_clear)
    return list_cleared
    print(f"valores duplicados:{list - duplicate_list}")


list_full=[[1, 2, 2, 3, 4, 4, 5, 6, 6, 7],
["Python", "SQL", "Python", "Java", "C++", "Java", "HTML", "CSS", "HTML", "JS"],
["Y", "Y", "N", "Y", "N", "N", "ERROR", "Y", "ERROR", "N"],
[10, 20.5, 10, 30, 20.5, 40, 50, 50, 60, 70],
[10, 20, 30, 40, 50, 60, 70, 80, 90, 100],
]

print(list_full)
print("--------------------------")
list_full_clear=find_duplicate(list_full)
print(list_full_clear)