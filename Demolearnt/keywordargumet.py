def show_student_details(**kwargs):
    for k,v in kwargs.items():
        print(k," -> ",v)

show_student_details(name="gou", course="sci",coll="reva")
        
def tell_me_sci(**kwargs):
    for k,v in kwargs.items():
        print(k," -> ",v)

tell_me_sci(name="shru", course="scie", uni="dhi", id="e45")
def give_me_details(**kwargs):
    for k,v in kwargs.items():
print(k," -> ",v)

def suggest_name(**keywords):
    for k,v in keywords.items():
        print(k," -> ",v)

suggest_name(name="gou", course="sci",coll="reva")