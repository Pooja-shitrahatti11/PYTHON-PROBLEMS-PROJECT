list_of_tuple=input("enter the list of tuples: ")
list_of_tuple=eval(list_of_tuple)
k=int(input("enter the column index: "))
product=1
for i in list_of_tuple:
    if k<len(i):
        product=product*i[k]
    else:
        print(f"invalid{k}")
        break
    print(product)