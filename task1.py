

def total_salary(path) -> tuple:
    try:
        total = 0
        count = 0

        with open(path) as file:
            for _line in file.readlines():
                total += int(_line.split(',')[-1])
                count += 1

        return (total, int(total / count))
    
    except ZeroDivisionError:
        return(0, 0)
        
    except Exception as err_msg:
        print(err_msg)
    

total, average = total_salary("task1_file.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")