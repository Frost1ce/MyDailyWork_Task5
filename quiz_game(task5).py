# import the lists from the questions.py and the random module to shuffle the questions
from questions import sports_questions
from questions import computer_math_questions
from questions import food_questions
import random

# MAIN GAME LOOP
def main():
	# Allows player to play again
	while True:
		print(
			"\n ===================="
			"\n PYTHON QUIZ GAME"
			"\n ===================="
			)

		#Display categories for the user to choose
		while True:
			category_choice = input(
				"\n Choose a category the questions will be \n based on your selected category\n"
				"\n PRESS [1]: Sports"
				"\n PRESS [2]: Computer & Maths"
				"\n PRESS [3]: Food & Cuisine\n"
				"\n Enter your input: "
				)

			if category_choice in ["1", "2", "3"]:
				break

			else:
				print(" Invalid Choice!, Please Enter only 1,2 or 3.")

		#Load the questions of the selected category
		if category_choice == "1":
			selected_category = sports_questions

		elif category_choice == "2":
			selected_category = computer_math_questions

		elif category_choice == "3":
			selected_category = food_questions

		#Randomize the question order
		random.shuffle(selected_category)

		#initialize score
		score = 0

		#Loop through all questions
		for index, question_data in enumerate(selected_category, start=1):

			print(
				"\n -------------------------"
				f"\n Question {index} / 10"
				"\n -------------------------\n"
				)

			#Display question
			print(f"\n {question_data['question']}\n")

			#Display options
			print(
				f"\n A) {question_data['options']['a']}"
				f"\n B) {question_data['options']['b']}"
				f"\n C) {question_data['options']['c']}"
				f"\n D) {question_data['options']['d']}\n"
				)

			#Ask for answer and validate user input
			while True:
				user_answer= input("\n Your answer (a/b/c/d):  ").lower()

				if user_answer in ["a","b","c","d"]:
					break

				else:
					print(" Invalid input! Please enter only a,b,c or d.")

			#Check answer
			if user_answer == question_data["answer"]:
				print("\n Correct!")
				score += 10

			else:
				print(
					"\n Wrong!"
					f"\n Correct answer: {question_data['answer'].upper()})"
					f" {question_data['correct_text']}"
					)

		#Show result
		print(
			"\n ===================="
			"\n     QUIZ RESULT"
			"\n ===================="
			)

		print(f"\n Your Score: {score} / 100")

		#Show performance message
		if score >= 90:
			print(" Excellent!")

		elif score >= 70:
			print(" Great job!")

		elif score >= 50:
			print(" Good effort!")

		elif score >= 30:
			print(" Nice try! You can do better!")

		else:
			print(" Better luck next time!")

		# Ask if want to play again
		while True:
			play_again = input("\n Do you want to play again (y/n): ").lower()

			if play_again == "y":
				break

			elif play_again == "n":
				print("\n Thanks for playing!")
				return

			else:
				print("Invalid input, Please enter only y or n.")

if __name__ == "__main__":
	main()