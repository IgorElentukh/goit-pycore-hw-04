from pathlib import Path


def total_salary(path):
    path = Path(path)
    total = 0
    count = 0
    average_salary = 0

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                personal_data = line.strip().split(",")

                if not personal_data:
                    continue

                total += int(personal_data[1])
                count += 1

        if count > 0:
            average_salary = total / count

        return total, average_salary
            
    except FileNotFoundError:
        print("Файл не знайдено")
        return (0, 0)
    

if __name__ == "__main__":
    total, average = total_salary(r"C:\Users\Igor\Desktop\Cybersecurity\Projects\goit-pycore-hw-04\salary_file.txt")
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")