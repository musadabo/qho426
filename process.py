def create_csv_list():
    data = []
    with open("disneyland_reviews.csv","r",encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        header=next(reader)
        for row in reader:
            data.append(row)
    return data
def menu_option():
    print("Please enter one of the following  options: ")
    print ("[A] View Data \n[B] visualize Data \n[C] Exit")

    print()