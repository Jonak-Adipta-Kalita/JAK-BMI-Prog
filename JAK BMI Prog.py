# to calculate the BMI = kg /m square

weight_in_kg = float(input ("Please enter your freaking weight (in KG): "))
height_in_centimeter = float (input ("Please enter your freaking height (in CM): "))
bmi = weight_in_kg / ( height_in_centimeter * height_in_centimeter)
print ("BMI: ",bmi)

if bmi < 0.0029:
    print ("OMG! You are overweight.")
if bmi == 0.0029:
    print ("Congrats! You are normal")
if bmi > 0.0029:
    print ("Oops You are underweight")
