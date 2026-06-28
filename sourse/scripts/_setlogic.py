import os
import json


def get_size2():
    path = r"C:\$Recycle.Bin"

    total_size = 0

    for root, _, files in os.walk(path):
        for file in files:
            if file.startswith("$R"):

                file_path = os.path.join(root, file)
                file_size = os.path.getsize(file_path)
                total_size += file_size

    with open("sourse/TrashData.json", 'r') as file:
        data = json.load(file)
        
    data['currentsize'] = total_size

    with open("sourse/TrashData.json", "w") as file:
        json.dump(data, file, indent=4)



def get_size():

    path = r"C:\$Recycle.Bin" #add OS detector

    total_size = 0
    txt_size = 0
    img_size = 0
    med_size = 0 
    sys_size = 0
    oth_size = 0

    for root, _, files in os.walk(path):
        for file in files:
            if file.startswith("$R"):

                file_path = os.path.join(root, file)
                file_size = os.path.getsize(file_path)
                total_size += file_size
                    
                _, ext = os.path.splitext(file)
                ext = ext.lower()
                    
                if ext in [".txt", ".doc", ".docx", ".pdf", ".rtf"]:
                    txt_size += file_size
                elif ext in [".png", ".jpg", ".jpeg", ".gif"]:
                   img_size += file_size
                elif ext in [".mp4", ".mp3", ".wav"]:
                    med_size += file_size
                elif ext in [".sys", ".zip"]:
                    sys_size += file_size
                else:
                    oth_size += file_size
                        
    
    with open("sourse/TrashData.json", 'r') as file:
        data = json.load(file)
        
    data['currentsize'] = total_size
    data['docsize'] = txt_size
    data['imgsize'] = img_size
    data['medsize'] = med_size
    data['syssize'] = sys_size
    data['othsize'] = oth_size

    with open("sourse/TrashData.json", "w") as file:
        json.dump(data, file, indent=4)

















#     print(f"Text Size: {txt_size} bytes")
#     print(f"Image Size: {img_size} bytes")
#     print(f"Media Size: {med_size} bytes")
#     print(f"System Size: {sys_size} bytes")
#     print(f"Other Size: {oth_size} bytes")
    
#     # return total_size

# # path = r"C:\$Recycle.Bin" 

# get_size()
