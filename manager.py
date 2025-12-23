import json
import os

class Employee:
    def __init__(self, id, name, position):
        self.id=id
        self.name=name
        self.position=position

    def saveData(self):
        #path to your json file
        filename="details.json"
        data={}
        if(os.path.exists(filename)):
            try:
                with open("details.json", 'r')as file:
                    data=json.load(file)
            except json.JSONDecodeError: #file corrupt error
                print("File is corrupt/ unreadable. Creating a new file")   
                data={}

        data[str(self.id)]={
            "name":self.name,
            "position":self.position
        }
        with open(filename, 'w')as f:
            json.dump(data, f, indent=4)
            print("Data uploaded")
    
    def editData(self, name=None, position=None):
        filename="details.json"
        if(os.path.exists(filename)):
            try:
                with open("details.json", 'r')as file:
                    data=json.load(file)
            except json.JSONDecodeError:
                print("File is corrupt. Cannot edit data.")
                return

            if str(self.id) in data:
                if name:
                    data[str(self.id)]["name"]=name
                if position:
                    data[str(self.id)]["position"]=position
                
                with open(filename, 'w')as f:
                    json.dump(data, f, indent=4)
                    print("Data edited successfully")
            else:
                print("Employee ID not found.")
        else:
            print("No data file found to edit.")
    
    def deleteData(self):
        filename="details.json"
        if(os.path.exists(filename)):
            try:
                with open("details.json", 'r')as file:
                    data=json.load(file)
            except json.JSONDecodeError:
                print("File is corrupt. Cannot delete data.")
                return

            if str(self.id) in data:
                del data[str(self.id)]
                with open(filename, 'w')as f:
                    json.dump(data, f, indent=4)
                    print("Data deleted successfully")
            else:
                print("Employee ID not found.")
        else:
            print("No data file found to delete from.")