import json
import os


# Get project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Knowledge base folder path
KNOWLEDGE_BASE = os.path.join(
    BASE_DIR,
    "data",
    "knowledge_base"
)


def load_json_files():

    all_questions = []

    print("\n===================================")
    print("Loading Interview Knowledge Base...")
    print("===================================\n")


    if not os.path.exists(KNOWLEDGE_BASE):
        print("Knowledge base folder not found!")
        return []


    for filename in os.listdir(KNOWLEDGE_BASE):

        if filename.endswith(".json"):

            filepath = os.path.join(
                KNOWLEDGE_BASE,
                filename
            )

            print(f"Reading : {filename}")


            # Detect role from filename

            if "data_analyst" in filename.lower():
                role = "Data Analyst"

            elif "full_stack" in filename.lower():
                role = "Full Stack Developer"

            elif "hr" in filename.lower():
                role = "HR"

            elif "project" in filename.lower():
                role = "Project"

            elif "genai" in filename.lower():
                role = "Generative AI"

            else:
                role = "General"



            try:

                with open(
                    filepath,
                    "r",
                    encoding="utf-8"
                ) as file:


                    questions = json.load(file)


                    for q in questions:


                        # Add metadata

                        q["role"] = role


                        if "category" not in q:
                            q["category"] = "General"


                        if "difficulty" not in q:
                            q["difficulty"] = "Medium"



                        # Create searchable text
                        q["text"] = f"""
Role: {q['role']}

Category: {q['category']}

Difficulty: {q['difficulty']}

Question:
{q.get('question','')}

Answer:
{q.get('answer','')}
"""


                    all_questions.extend(questions)



            except Exception as e:

                print(
                    f"Error reading {filename}: {e}"
                )



    print("\n===================================")
    print(
        f"Total Questions Loaded : {len(all_questions)}"
    )
    print("===================================\n")


    return all_questions




if __name__ == "__main__":


    data = load_json_files()


    if data:

        print("\nSample Data:\n")

        print(data[0])