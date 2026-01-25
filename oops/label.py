def label_gen(*args,**kwargs):
    for arg in args:
        print(arg,end=" ")
    print()
    
    if "house_no" in kwargs:
        print(f"{kwargs.get("house_no")}")
    print(f"{kwargs.get("city")}, {kwargs.get("state")} {kwargs.get("country")}")

label_gen("Abhishek","Mehra",house_no= 270,city= "Indore", state = "MP", country = "India")