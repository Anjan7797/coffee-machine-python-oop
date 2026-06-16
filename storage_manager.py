import json

class StorageManager:

    def load_data(self):
        with open("data.json", "r") as file:
            data = json.load(file)

        return data["resources"], data["money"], data["history"]

    def save_data(self, resources, profit, history):
        data = {
            "resources": resources,
            "money": profit,
            "history": history
        }

        with open("data.json", "w") as file:
            json.dump(data, file, indent=4)