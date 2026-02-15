from pathlib import Path


def get_cats_info(path):
    path = Path(path)
    cats_list = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                data_line = line.strip().split(",")

                if not data_line:
                    continue

                cats_info = {
                    "id": data_line[0], 
                    "name": data_line[1], 
                    "age": data_line[2]
                    }
                cats_list.append(cats_info)
        return cats_list

    except FileNotFoundError:
        print("Файл не знайдено")
        return None
    

if __name__ == "__main__":
    cats_info = get_cats_info(r"C:\Users\Igor\Desktop\Cybersecurity\Projects\goit-pycore-hw-04\cats.txt")
    print(cats_info)
