import csv
import random

def generate_data(num_records=500):
    companies = [
        "RELIANCE INDUSTRIES LIMITED", "TATA CONSULTANCY SERVICES LIMITED", "HDFC BANK LIMITED",
        "INFOSYS LIMITED", "NTPC LIMITED", "TATA STEEL LIMITED", "ITC LIMITED",
        "INDIAN OIL CORPORATION LIMITED", "ICICI BANK LIMITED", "WIPRO LIMITED",
        "HCL TECHNOLOGIES LIMITED", "HINDUSTAN UNILEVER LIMITED", "LARSEN AND TOUBRO LIMITED",
        "AXIS BANK LIMITED", "MARUTI SUZUKI INDIA LIMITED", "BHARAT PETROLEUM CORPORATION LIMITED",
        "MAHINDRA AND MAHINDRA LIMITED", "COAL INDIA LTD", "SUN TV NETWORK LIMITED",
        "TITAN COMPANY LIMITED", "ASIAN PAINTS LIMITED", "BAJAJ FINANCE LIMITED"
    ]
    
    titles = [
        "HR Intern", "Software Development Intern", "Electrical Engineering Intern",
        "Consulting Intern", "Chemical Engineering Intern", "Data Analyst Intern",
        "Research Intern", "Business Analyst Intern", "Operations Intern",
        "Marketing Intern", "Finance Intern", "Mechanical Engineering Intern"
    ]
    
    sectors = [
        "Pharmaceuticals", "Finance", "Manufacturing", "Aerospace", "Telecom",
        "Construction", "Banking", "Retail", "Energy", "IT", "Consulting",
        "Automobile", "Healthcare", "FMCG"
    ]
    
    educations = [
        "BCA", "B.Tech Chemical", "Diploma", "MBA", "B.Tech CS", "B.Tech Civil",
        "B.Sc", "B.Tech ME", "B.Tech EE", "Any Graduate", "B.Com", "M.Sc"
    ]
    
    skills_list = [
        "Python; Excel", "Customer Service; Problem Solving", "Java; SQL",
        "Communication; Teamwork", "Project Management; MS Office",
        "Data Analysis; Machine Learning", "CAD; SolidWorks",
        "Research; Report Writing", "AutoCAD; Structural Design",
        "Finance; Excel", "Marketing; Social Media", "HTML; CSS; JavaScript"
    ]
    
    locations = [
        "Kolkata", "Mumbai", "Pune", "Chennai", "Noida", "Hyderabad",
        "Delhi", "Gurgaon", "Bangalore", "Remote"
    ]
    
    modes = ["Remote", "On-site", "Hybrid"]

    output_file = 'data/internships.csv'
    
    print(f"Generating {num_records} records to {output_file}...")
    
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['InternshipID', 'CompanyName', 'Title', 'Sector', 'Education', 'Skills', 'Location', 'Stipend', 'Mode'])
        
        for i in range(1, num_records + 1):
            company = random.choice(companies)
            title = random.choice(titles)
            sector = random.choice(sectors)
            education = random.choice(educations)
            skills = random.choice(skills_list)
            location = random.choice(locations)
            stipend = random.randint(5000, 50000)
            mode = random.choice(modes)
            
            # Make sure location matches mode if Remote
            if location == "Remote":
                mode = "Remote"
            elif mode == "Remote":
                location = "Remote"
            
            writer.writerow([i, company, title, sector, education, skills, location, stipend, mode])
            
    print("Done!")

if __name__ == "__main__":
    generate_data()
