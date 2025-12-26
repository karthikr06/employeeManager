import json
import os

filename="details.json"
nameFile="nameFile.json"
class Employee:
    def saveData(self, id, name, position):
        data={}
        if(os.path.exists(filename)):
            try:
                with open(filename, 'r')as file:
                    data=json.load(file)
                with open(nameFile, 'r')as nfile:
                    names=json.load(nfile)
            except json.JSONDecodeError: #file corrupt error
                print("File is corrupt/ unreadable. Creating a new file")   
                data={}
                names={}
        else:
            names={}

        if str(id) in data:
            print("Employee ID already exists. Use editData to modify existing data.")
            return
        
        data[str(id)]={
            "name":name,
            "position":position
        }
        if name in names:
            names[name].append(id)
        else:
            names[name]=[id]

        with open(nameFile, 'w')as nfile:
            json.dump(names, nfile, indent=4)

        with open(filename, 'w')as f:
            json.dump(data, f, indent=4)
            print("Data uploaded")
    
    def editData(self, id, name=None, position=None):
        if(os.path.exists(filename)):
            try:
                with open(filename, 'r')as file:
                    data=json.load(file)
                with open(nameFile, 'r')as nfile:
                    names=json.load(nfile)
            except json.JSONDecodeError:
                print("File is corrupt. Cannot edit data.")
                return

            if str(id) in data:
                if name:
                    #finding the name and removing the id from it
                    old_name=data[str(id)]["name"]
                    if old_name in names: #deleting the old id entry
                        entry=names[old_name]
                        try:
                            entry.remove(id)
                        except:
                            entry=[]
                        if(len(entry)==0):
                            del names[old_name]
                        else:
                            names[old_name]=entry

                    #appending the new id to the new name
                    names[(name)]=names[name].append(id) if name in names else [self.id]

                    with open("nameFile.json", 'w')as nfile:
                        json.dump(names, nfile, indent=4) #updating names file

                    #adding the new name with id
                    data[str(id)]["name"]=name

                if position: #updating position
                    data[str(id)]["position"]=position
                
                with open(filename, 'w')as f:
                    json.dump(data, f, indent=4)
                    print("Data edited successfully")
            else:
                print("Employee ID not found.")
        else:
            print("No data file found to edit.")
    
    def deleteData(self, id):
        if(os.path.exists(filename)):
            try:
                with open(filename, 'r')as file:
                    data=json.load(file)
                with open(nameFile, 'r')as nfile:
                    names=json.load(nfile)
            except json.JSONDecodeError:
                print("File is corrupt. Cannot delete data.")
                return
            
            if str(id) in data:
                old_name=data[str(id)]["name"]
                if old_name in names: #deleting the name id entry
                    entry=names[old_name]
                    try:
                        entry.remove(id)
                    except:
                        entry=[]
                    if(len(entry)==0):
                        del names[old_name]
                    else:
                        names[old_name]=entry

                with open("nameFile.json", 'w')as nfile:
                    json.dump(names, nfile, indent=4) #updating names file

                del data[str(id)]
                with open(filename, 'w')as f:
                    json.dump(data, f, indent=4)
                    print("Data deleted successfully")
            else:
                print("Employee ID not found.")
        else:
            print("No data file found to delete from.")

    def displayAllData(self):
        filename="details.json"
        if(os.path.exists(filename)):
            try:
                with open("details.json", 'r')as file:
                    data=json.load(file)
            except json.JSONDecodeError:
                print("File is corrupt. Cannot display data.")
                return

            for id in data:
                emp_data=data[str(id)]
                print(f"ID: {id}")
                print(f"Name: {emp_data['name']}")
                print(f"Position: {emp_data['position']}")
                print("-----")
        else:
            print("No data file found to display from.")

    def displayData(self, id):
        filename="details.json"
        if(os.path.exists(filename)):
            try:
                with open("details.json", 'r')as file:
                    data=json.load(file)
            except json.JSONDecodeError:
                print("File is corrupt. Cannot display data.")
                return

            if str(id) in data:
                emp_data=data[str(id)]
                print(f"ID: {id}")
                print(f"Name: {emp_data['name']}")
                print(f"Position: {emp_data['position']}")
            else:
                print("Employee ID not found.")
        else:
            print("No data file found to display from.")

def main():
    E=Employee()
    print("Options: ")
    print("1. Add Data")
    print("2. Edit Data")
    print("3. Delete Data")
    print("4. Display Data")
    print("0. Exit")
    while True:
        choice=input("Enter choice: ")
        if choice=='1':
            id=input("Enter Employee ID: ")
            name=input("Enter Employee Name: ")
            position=input("Enter Employee Position: ")
            if(id==None):
                print("Employee ID cannot be empty.")
                continue
            E.saveData(id, name, position)
        elif choice=='2':
            id=input("Enter Employee ID to edit: ")
            name=input("Enter new name (leave blank to keep unchanged): ")
            position=input("Enter new position (leave blank to keep unchanged): ")
            name=name if name.strip() else None
            position=position if position.strip() else None
            E.editData(id, name, position)
        elif choice=='3':
            id=input("Enter Employee ID to delete: ")
            E.deleteData(id)
        elif choice=='4':
            sub_choice=input("Display (1) All Data or (2) Specific ID? ")
            if sub_choice=='1':
                E.displayAllData()
            elif sub_choice=='2':
                id=input("Enter Employee ID to display: ")
                E.displayData(id)
            else:
                print("Invalid sub-choice.")
        elif choice=='0':
            print("Exiting.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
