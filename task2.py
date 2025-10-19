

def get_cats_info(path):
    cats = []
    try:
        with open(path) as file:
            for line in file.readlines():
                id, name, age = line.split(',')
                cats.append({'id': id, 'name': name, 'age': int(age)})

        return cats

    except Exception as err_msg:
        print(err_msg)



cats_info = get_cats_info("task2_file.txt")
print(cats_info)