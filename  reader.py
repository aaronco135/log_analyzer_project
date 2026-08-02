import csv


def get_from_csv(path):
   try : 
      with open(path, 'r') as file:
          reader = csv.reader(file)
          rows = list(reader)[1:]
          return rows
          
   except Exception as e:
         print(f"Error occurred while reading CSV: {e}")
        

def return_port_only(data):
    if len(data) > 0:
       only_ports =  [item[1] for item in data]
       return only_ports


def return_sensitive_data(data):
    if len(data) > 0:
        all_sensitives = [item for item in data if item[3] == '23' or  item[3] =='22' or item[3] =='3389']
        return all_sensitives
    
def return_big_data(data):
     if len(data) > 0:
         big_data = [item for item in data if int(item[5]) > 5000]
         return big_data
     

def return_big_flagged(data):
     if len(data) > 0:
         elm_flagged = []
         for elm in data:
             new_elm = elm.copy()
             if int(elm[5]) > 5000:
                 new_elm.append("LARGE")
             else :
                 new_elm.append("NORMAL")
             elm_flagged.append(new_elm)
                 
         return elm_flagged
     
