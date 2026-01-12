def main_menu(data):
    title = "Disneyland Review Analyser"
    while True:
        print("-" * len(title))
        print(title)
        print("-" * len(title))
        print("Please select an option:")
        print("[A]. View Review Data")
        print("[B]. Visualise Review Data")
        print("[C]. Export park summary to file")
        print("[X]. Exit program")

        choice = input("Please select an option: ").upper()

        if choice == "A":
            print("You have chosen option A - View Review Data")
            view_review_data_menu(data)
        elif choice == "B":
            print("You have chosen option B - Visualise Review Data")
            visualise_review_data_menu(data)
        elif choice == "C":
            print("You have chosen option C - Export park summary to file")
            export_review_data_menu(data)
        elif choice == "X":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Please select A, B, C or X")


def view_review_data_menu(data):
    print("Please enter one of the following options:")
    print("[A]. View review by parks")
    print("[B]. Number of Reviews by park and Reviewer Location")
    print("[C]. Average score per year by park")
    print("[D]. Average score per park by Reviewer Location")

    sub_choice = input("Enter your choice:").upper()

    if sub_choice == "A":
        print("You have chosen option A - view review by parks")
        park = input("Enter the name of the park:")
        view_review_by_park(data, park)

    elif sub_choice == "B":
        print("You have chosen option B - number of reviews by park")
        park = input("Enter the name of the park:")
        location = input("Enter the name of the Reviewer Location:")
        number_of_reviews_by_park(data, park, location)


    elif sub_choice == "C":
        print("You have chosen option C - average score per year by park")
        park = input("Enter the name of the park:")
        year = input("Enter the Year:")
        average_score_per_year(data, park, year)


    elif sub_choice == "D":
        print("You have chosen option D - average score per park by Reviewer Location")
        location = input("Enter the name of the Reviewer Location:")
        average_score_per_location(data, location)
    else:
        print("Invalid choice. Please select A, B, C or D")


def visualise_review_data_menu(data):
    print("Please enter one of the following options:")
    print("[A]. Most reviewed parks")
    print("[B]. Average scores")
    print("[C]. Most popular Month by Park")

    sub_choice = input("Enter your choice:").upper()

    if sub_choice == "A":
        print("You have chosen option A - Most reviewed parks")
        most_reviewed_parks(data)

    elif sub_choice == "B":
        print("You have chosen option B - Average scores")
        park = input("Enter the name of the park:")
        average_scores(data, park)

    elif sub_choice == "C":
        print("You have chosen option C - Most popular month by park")
        park = input("Enter the name of the park:")
        most_popular_month_by_park(data, park)
    else:
        print("Invalid choice. Please select A, B, or C")

def export_review_data_menu(data):
    from process import export_review_data
    export_review_data(data)