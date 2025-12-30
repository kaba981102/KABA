height=int(input("請輸入你的身高"))
weight=int(input("請輸入你的體重"))
BMI=float((height)/100)
BMI=float((weight)/(BMI*BMI))
if BMI>24:
 print("你的BMI是"+str(BMI)+"體位異常")
elif BMI<18.5:
  print("你的BMI是"+str(BMI)+"體重過輕")
elif 24>BMI>18.5:
  print("你的BMI是"+str(BMI)+"體重標準")