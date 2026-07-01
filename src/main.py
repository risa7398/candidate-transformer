import json

from src.parser import parse_csv, parse_resume
from src.extractor import extract_resume_data
from src.canonical import create_empty_candidate
from src.merger import merge_sources
from src.projection import project
from src.validator import validate


def main():
    print("========================================")
    print(" Candidate Transformer Pipeline")
    print("========================================\n")

    # Step 1: Read input files
    csv_data = parse_csv("inputs/recruiter.csv")
    resume_text = parse_resume("inputs/resume.txt")

    # Step 2: Extract data from resume
    resume_data = extract_resume_data(resume_text)

    # Step 3: Create empty canonical profile
    candidate = create_empty_candidate()

    # Step 4: Merge recruiter CSV + resume
    candidate = merge_sources(candidate, csv_data, resume_data)

    # Step 5: Validate candidate
    validation = validate(candidate)

    if not validation["valid"]:
        print("Validation Failed!")
        print(validation)
        return

    # Step 6: Project output using configuration
    candidate = project(candidate, "config/default.json")

    # Step 7: Display JSON
    print("Final Candidate Profile:\n")
    print(json.dumps(candidate, indent=4))

    # Step 8: Save output
    with open("outputs/final_candidate.json", "w", encoding="utf-8") as outfile:
        json.dump(candidate, outfile, indent=4)

    print("\nOutput saved to outputs/final_candidate.json")
    print("\nPipeline completed successfully!")


if __name__ == "__main__":
    main()