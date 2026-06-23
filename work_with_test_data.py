import json
import csv

with open('users.json', 'r', encoding='UTF-8') as file_json:
    result_data = [{"name": object_json["name"], "gender": object_json["gender"], "address": object_json["address"],
                    "age": object_json["age"], "books": []} for object_json in json.load(file_json)]

with open('books.csv', 'r', encoding='UTF-8') as file_csv:
    rows = csv.DictReader(file_csv, delimiter=',', quotechar='"')
    index = 0
    for row in rows:
        if index >= len(result_data):
            index = 0
        result_data[index]["books"].append({"title": row["Title"], "author": row["Author"], "pages": row["Pages"], "genre": row["Genre"]})
        index += 1

with open('result.json', 'w', encoding='UTF-8') as file_write:
    json.dump(result_data, file_write, indent=4)

