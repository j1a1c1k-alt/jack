grade = [0]*6
total=0
print("請輸入1-5號同學成績:")
for i in range(1,6):
    grade[i]=float(input())
    total=total+grade[i]
    grade[0]=total/5
print("全班的平均成績為:",grade[0])