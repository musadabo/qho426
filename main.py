import csv
from tui import main_menu


def load_data():
    with open("data/disneyland_reviews.csv") as file:
        reader = csv.reader(file)
        header = next(reader)
        data = list(reader)
    return data


def main():
    data = load_data()
    main_menu(data)


if __name__ == "__main__":
    main()