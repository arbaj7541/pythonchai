import pymongo
from bson.objectid import ObjectId, InvalidId

# MongoDB connection
client = pymongo.MongoClient("mongodb+srv://youtubepi:youtubepi@cluster0.wpxg284.mongodb.net/")
db = client["ytmanager"]
video_collection = db["videos"]
admin_collection = db["admin"]


print("Connected to collection:", video_collection.name)

# Function to add video
def Add_video(name, time):
    video_collection.insert_one({"name": name, "time": time})
    print(" Video added.")

# Function to list videos
def list_video():
    for video in video_collection.find():
        print(f"ID: {video['_id']}, Name: {video['name']}, Time: {video['time']}")

# Function to update video
def update_video(video_id, new_name, new_time):
    try:
        obj_id = ObjectId(video_id)
    except InvalidId:
        print(f" Invalid video_id: {video_id}")
        return

    result = video_collection.update_one(
        {'_id': obj_id},
        {'$set': {'name': new_name, 'time': new_time}}
    )

    if result.modified_count > 0:
        print(" Video updated successfully.")
    else:
        print(" No video found with that ID or no changes made.")

# Function to delete video
def delete_video(video_id):
    try:
        obj_id = ObjectId(video_id)
    except InvalidId:
        print(f" Invalid video_id: {video_id}")
        return

    result = video_collection.delete_one({'_id': obj_id})

    if result.deleted_count > 0:
        print(" Video deleted successfully.")
    else:
        print(" No video found with that ID.")
        
def add_admins(name, email, password):
    admin_collection.insert_one({"name": name, "email": email, "password": password})
    
def admin_list():
    for admin in admin_collection.find():
        print(f"ID: {admin['_id']}, Name: {admin['name']}, Email: {admin['email']}")

# Main menu
def main():
    while True:
        print("\n=== YouTube Manager | Choose Option ===")
        print("1. List all videos")
        print("2. Add video")
        print("3. Update video")
        print("4. Delete video")
        print("5. List Of Admin")
        print("6. Add Admin")
        print("7. Exit app")

        choice = input("Enter your choice: ")

        if choice == '1':
            list_video()
        elif choice == '2':
            name = input("Enter the video name: ")
            time = input("Enter the duration of video: ")
            Add_video(name, time)
        elif choice == '3':
            video_id = input("Enter the video ID to update: ")
            name = input("Enter the new video name: ")
            time = input("Enter the new duration: ")
            update_video(video_id, name, time)
        elif choice == '4':
            video_id = input("Enter the video ID to delete: ")
            delete_video(video_id)
        elif choice == '5':
            admin_list()
        elif choice == '6':
            name = input("Enter Admin Name: ")
            email = input("enter email: ")
            password = input("Enter the password: ")
            add_admins(name,email,password)
        elif choice == '7':
            print(" Exiting...")
            break
        else:
            print(" Invalid choice. Try again.")

if __name__ == "__main__":
    main()
