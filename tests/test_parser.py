from src.parser import parse_csv, parse_resume

csv_data = parse_csv("inputs/recruiter.csv")
resume = parse_resume("inputs/resume.txt")

print("CSV Data:")
print(csv_data)

print("\nResume Text:")
print(resume)