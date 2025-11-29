product_id=input("enter the product ID:").split()
print("enter the k value:")
k=int(input())
result=[]
for i in product_id:
    if i not in result:
        count=0
        for item in product_id:
            if item==i:
                count=count+1
        if count>k:
            print(f"product ID {i}:{count}times")
        result.append(i)