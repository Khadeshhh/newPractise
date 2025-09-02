import random


questions_data = {
    "easy": [
        {
            "question": "What planet do we live on?",
            "options": ["A) Mars", "B) Earth", "C) Venus", "D) Jupiter"],
            "answer": "B"
        },
        {
            "question": "Which gas do humans need to breathe?",
            "options": ["A) Carbon Dioxide", "B) Nitrogen", "C) Oxygen", "D) Helium"],
            "answer": "C"
        },
        {
            "question": "How many legs does an insect have?",
            "options": ["A) 6", "B) 8", "C) 4", "D) 10"],
            "answer": "A"
        },
        {
            "question": "Which star is at the center of our solar system?",
            "options": ["A) The Sun", "B) Polaris", "C) Sirius", "D) Alpha Centauri"],
            "answer": "A"
        },
        {
            "question": "What force keeps us on the ground?",
            "options": ["A) Magnetism", "B) Gravity", "C) Friction", "D) Pressure"],
            "answer": "B"
        },
        {
            "question": "What is the boiling point of water at sea level?",
            "options": ["A) 50°C", "B) 75°C", "C) 100°C", "D) 150°C"],
            "answer": "C"
        },
        {
            "question": "Which part of the body pumps blood?",
            "options": ["A) Brain", "B) Lungs", "C) Heart", "D) Kidney"],
            "answer": "C"
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["A) Venus", "B) Saturn", "C) Mars", "D) Mercury"],
            "answer": "C"
        },
        {
            "question": "Which sense organ is used to see?",
            "options": ["A) Nose", "B) Tongue", "C) Eye", "D) Ear"],
            "answer": "C"
        },
        {
            "question": "What do bees collect from flowers?",
            "options": ["A) Water", "B) Nectar", "C) Dust", "D) Soil"],
            "answer": "B"
        }
    ],
    "medium": [
        {
            "question": "Which gas makes up most of the Earth’s atmosphere?",
            "options": ["A) Oxygen", "B) Nitrogen", "C) Carbon Dioxide", "D) Hydrogen"],
            "answer": "B"
        },
        {
            "question": "What type of blood cells fight infections?",
            "options": ["A) Red", "B) White", "C) Platelets", "D) Plasma"],
            "answer": "B"
        },
        {
            "question": "Which is the largest organ in the human body?",
            "options": ["A) Liver", "B) Skin", "C) Heart", "D) Brain"],
            "answer": "B"
        },
        {
            "question": "Which planet has the most moons?",
            "options": ["A) Jupiter", "B) Saturn", "C) Neptune", "D) Uranus"],
            "answer": "B"
        },
        {
            "question": "What is the hardest natural substance?",
            "options": ["A) Gold", "B) Iron", "C) Diamond", "D) Steel"],
            "answer": "C"
        },
        {
            "question": "Which vitamin is produced when sunlight hits the skin?",
            "options": ["A) Vitamin A", "B) Vitamin C", "C) Vitamin D", "D) Vitamin K"],
            "answer": "C"
        },
        {
            "question": "What type of star is the Sun?",
            "options": ["A) Neutron", "B) Red Giant", "C) Yellow Dwarf", "D) White Dwarf"],
            "answer": "C"
        },
        {
            "question": "What is the study of fossils called?",
            "options": ["A) Botany", "B) Zoology", "C) Paleontology", "D) Geology"],
            "answer": "C"
        },
        {
            "question": "Which blood type is known as the universal donor?",
            "options": ["A) A", "B) B", "C) O Negative", "D) AB Positive"],
            "answer": "C"
        },
        {
            "question": "What is H2O commonly known as?",
            "options": ["A) Oxygen", "B) Hydrogen", "C) Water", "D) Carbon Dioxide"],
            "answer": "C"
        }
    ],
    "hard": [
        {
            "question": "Who developed the theory of general relativity?",
            "options": ["A) Isaac Newton", "B) Albert Einstein", "C) Galileo Galilei", "D) Nikola Tesla"],
            "answer": "B"
        },
        {
            "question": "Which part of the cell contains genetic material?",
            "options": ["A) Nucleus", "B) Cytoplasm", "C) Cell Wall", "D) Mitochondria"],
            "answer": "A"
        },
        {
            "question": "What is the chemical symbol for gold?",
            "options": ["A) Ag", "B) Au", "C) Gd", "D) Go"],
            "answer": "B"
        },
        {
            "question": "Which planet rotates on its side?",
            "options": ["A) Earth", "B) Venus", "C) Uranus", "D) Saturn"],
            "answer": "C"
        },
        {
            "question": "What is the powerhouse of the cell?",
            "options": ["A) Ribosome", "B) Nucleus", "C) Mitochondria", "D) Lysosome"],
            "answer": "C"
        },
        {
            "question": "What is the speed of light in vacuum?",
            "options": ["A) 3,000 km/s", "B) 30,000 km/s", "C) 300,000 km/s", "D) 3,000,000 km/s"],
            "answer": "C"
        },
        {
            "question": "What is the most abundant element in the universe?",
            "options": ["A) Oxygen", "B) Hydrogen", "C) Helium", "D) Carbon"],
            "answer": "B"
        },
        {
            "question": "What is the pH value of pure water?",
            "options": ["A) 5", "B) 6", "C) 7", "D) 8"],
            "answer": "C"
        },
        {
            "question": "Which scientist is known as the father of modern chemistry?",
            "options": ["A) Dmitri Mendeleev", "B) Antoine Lavoisier", "C) Robert Boyle", "D) Marie Curie"],
            "answer": "B"
        },
        {
            "question": "What is the chemical formula for table salt?",
            "options": ["A) NaCl", "B) KCl", "C) CaCO3", "D) Na2SO4"],
            "answer": "A"
        }
    ]
}

def play_quiz():
    score = 0
    level_order = ["easy", "medium", "hard"]

    for level in level_order:
        print(f"\n--- LEVEL: {level.upper()} ---")
        level_questions = questions_data[level]
        random.shuffle(level_questions)

        level_score = 0

        for q in level_questions:
            print("\n" + q["question"])
            for option in q["options"]:
                print(option)
            answer = input("Your answer (A/B/C/D): ").upper()
            if answer == q["answer"]:
                print("Correct!")
                score += 1
                level_score += 1
            else:
                print(f"Wrong! The correct answer is {q['answer']}")

        # Passing condition (7/10)
        if level_score < 7:
            print(f"\nYou scored {level_score}/10 in {level.upper()} level. You needed at least 7 to pass. Game Over!")
            break
        else:
            print(f"\nCongrats! You passed {level.upper()} level!")

    print(f"\n🏁 Final Score: {score}/{sum(len(questions_data[l]) for l in level_order)}")


    try:
        with open("highscore.txt", "r") as f:
            highscore = int(f.read())
    except:
        highscore = 0

    if score > highscore:
        print("New High Score!")
        with open("highscore.txt", "w") as f:
            f.write(str(score))
    else:
        print(f"High Score to beat: {highscore}")


while True:
    play_quiz()
    again = input("\nDo you want to play again? (yes/no): ").lower()
    if again != "yes":
        print("Thanks for playing! ")
        break
