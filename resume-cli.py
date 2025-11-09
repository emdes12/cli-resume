# Resume Builder
from fpdf import FPDF

# first_name = input("Enter your First Name: ")
# surname = input("Enter your Surname: ")
# address=input("Your Address: ")
# phone= input("your Phone Number: ")
# email = input('Enter your Email Address: ')
# description=input("Profile Summary: ")
first_name = 'Muritala'
surname = "Alawiye"
address= 'Agbowo Ui, Ibadan, Oyo State'
phone= '09059084617'
email = 'naijabayz@gmail.com'
description= ' A nice, gentle and calm guy'
work_experience=[]
schools=[]
skills=[]


def add_school():
    school_name=input("School Name: ")
    study_year = input("Year of Study (e.g 1998-2003): ")
    cert_obtained = input("Certificate Obtained: ")
    
    schools.append({
        school_name,
        study_year,
        cert_obtained
    })
    
    return

# Add skills
def add_skills():
    skill: str = input("Enter Skill (use comma to seperate multi-skills): ")
    
    multi_skill = skill.split(',')
    
    if multi_skill:
        for skl in multi_skill:
            skills.append(skl)
    else:
        skills.append(skill)
        

def view_details():
    print("\n======= Info =======")
    print(f"Name: {surname} {first_name}")
    print(f"Address: {address}")
    print(f"Phone Number: {phone}")
    print("=======Skills=======")
    if len(skills) > 0:
        for skl in skills:
            print(skl)
    else:
        print(">>>>>>>> No Skills Inputed <<<<<<<<")
    print("======= School Attended =======")
    if len(schools) > 0:
        for lst in schools:
            print(lst)
    else:
        print(">>>>>>>> No School Added <<<<<<<<")

    
    


pdf = FPDF('P', 'mm', 'A4')

# add a new page
pdf.add_page()

# auto page break
pdf.set_auto_page_break(auto=True, margin=10)

# Header: Name and Info
fullname = f'{first_name} {surname}'
pdf.set_font("helvetica", "B", 18)
pdf.cell(200, 15, f'{fullname}', ln=True, align='C')

# Set pdf Properties
pdf.set_title(f"{surname} {first_name} CV - by resume.gen")

pdf.set_font('Arial', "", 10)
pdf.cell(200, 5, f'Address: {address}', ln=True, align='C')
pdf.cell(200, 5, f'Phone Number: {phone}', ln=True, align='C')
pdf.cell(200, 5, f'Email: {email}', ln=True, align='C')
pdf.ln()

# Rendering Profile Summary-Objective
pdf.set_font('Arial', "B", 12)
pdf.cell(80, 2, 'Profile Summary:', ln=True)
pdf.set_font('Arial', '', 10)
pdf.cell(80, 10, description, ln=1)

# Rendering Skills
pdf.set_font('Arial', "B", 12)
pdf.cell(80, 2, 'Skills:', ln=True)
for lst in skills:
    pdf.set_font('Arial', '', 10)
    pdf.cell(80, 10, lst, ln=1)


def generate_resume():
    pdf.output(f'{first_name}_resume.pdf')

while True:
    print(f'\n Welcome to Resume Builder\n\n1. Add Skills\n2. Add School\n3. Show My Details \n4. Generate Resume\n')
    opt = input("Select an Option: ")
    
    
    if opt == "1":
        add_skills()
    elif opt == "2":
        add_school()
    elif opt == "3":
        view_details()
    elif opt == '4':
        generate_resume()
    else:
        break

# generate_resume()