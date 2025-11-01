import os

# Replace 'your-service-account-file.json' with the path to your JSON key file
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "credential\\xxxxxx.json"


#The autoloader function
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
import google.auth


#Initialtion & Validating the credentials
creds, _ = google.auth.default()
service = build("drive", "v3", credentials=creds)


#The uploading function
def upload_basic(file_name, folder_id):
    #creds, _ = google.auth.default()

    try:
        # create drive api client
        #service = build("drive", "v3", credentials=creds)


        # metadata for the file to be uploaded on google drive
        g_file_name = file_name.replace(".pdf", "")
        file_metadata = {"name": f"{g_file_name}",
                         "parents" : [str(folder_id)]}
        
        # metadata for the file in this computer
        media = MediaFileUpload(f"uploading_files\\{file_name}", mimetype="application/pdf")
        
        
        # pylint: disable=maybe-no-member
        file = (
            service.files()
            .create(body=file_metadata, media_body=media, fields="id")
            .execute()
        )
        print(f'Uploaded file {file_name} - ID: {file.get("id")} to Folder: {folder_id}')
    
    except Exception as error:
        print(f"An error occurred: {error}")
        file = None

    return file.get("id") if file else None





#GET the matcing list
import csv

with open("matching\\xxxxx.csv", newline="") as f:
    file = csv.reader(f, delimiter=",")
    info_list = list(file)



#Counting the uploaded files
count = 0
case_not_uploaded = []

#Locating the uploading files
directory = "uploading_files"

#Reverse sorting the files to try upload from new to old
files = sorted(os.listdir(directory), reverse=True)


#Uploading the files one by one
for file in files:
    f_id = None
    file_case_code = file.split("_")[0]




    
        
    
    #Matching the file with the google folder id
    for case_code, folder_url in info_list:
        if(file_case_code == case_code):

            folder_id = folder_url.split('id=')[1].split("&usp=drive_copy")[0]
            f_id = folder_id
            break
        else:
            continue
    
    #If located, upload the file
    if (f_id):
        print(f"Uploading {file} to {f_id}")

        upload_basic(file, f_id)

        count += 1
    else:
        case_not_uploaded.append(file_case_code)
        continue
    


print("done")
print(f"Uploaded {count} files")
print(f"Files not uploaded: {list(dict.fromkeys(case_not_uploaded))}")

write_file = open("uploaded_status.txt", "w")
write_file.write(f"Uploaded {count} files\n")
write_file.write(f"Files not uploaded: {case_not_uploaded}")