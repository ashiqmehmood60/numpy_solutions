my_list=[1,2,3,4,5,6,7,8,9,10,22,102,64]
def count_even(List):
    count =0
    for i in range(len(List)):
        if List[i]%2==0:
            count+=1
            i+=1
        else:
            i+=1
    return count
print("Count of even number :",count_even(my_list))

