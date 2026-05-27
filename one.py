print("求平均值")
total=0
count=0
user_input =input("请输入数字（完成所以数字输入后，请输入q终止程序）:")
while user_input!="q":
    n=int(user_input)
    total=total+n
    count=count+1
    user_input = input("请输入数字（完成所以数字输入后，请输入q终止程序）:")
result=total/count
print ("您输入的数字平均值为"+str (result))