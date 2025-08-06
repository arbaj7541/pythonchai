import json

def load_videos():
    try:
        with open('youtubee.txt', 'r') as file:
            test = json.load(file)
            print(type(test))
            return test
    except FileNotFoundError:
        return []
    
def save_data_helper(videos):
    with open('youtubee.txt','w') as file:
        json.dump(videos,file)

def list_all_videos(videos):
    print("\n")
    print("*" * 70)
    for index, video in enumerate(videos, start=1):
        print(f"{index}. {video['name']}, Duration: {video['time']}")
    print("\n")
    ("*" * 70)
  
def  Add_new_video(videos):
    name = input("enter video name")
    time = input("enter video time")
    videos.append({'name':name, 'time':time})
    save_data_helper(videos)
    print('successfully')
    
def update_video(videos):
    list_all_videos(videos)
    index = int(input("enter the video number to update"))
    if 1 <= index <= len(videos):
        name = input("entert the new video name")
        time = input("enter the new video time")
        videos[index-1] = {'name':name, 'time':time}
        save_data_helper(videos)
    else:
        print("invalid details")
        
def delete_video(videos):
    list_all_videos(videos)
    index = int(input("enter the video numver to be deletion"))
    
    if 1<= index <= len(videos):
        del videos[index-1]
        save_data_helper(videos)
    else:
        print("delete successfully")
    

def main():
    
    videos = load_videos()
    while True:
        print("\n Youtube Manager | choose videoes")
        print("List All Videos")
        print("Add new Video")
        print("update a youtube video")
        print("delete a youtube video")
        print("exit App")
        
        choice = input("Enter your choice")
        
        match choice:
            case '1':
                list_all_videos(videos)
            case '2':
                Add_new_video(videos)
            case '3':
                update_video(videos)
            case '4':
                delete_video(videos)
            case '5':
                print("exit the youtube app, !GOODBYE")
            case _:
                print("invalide details")
                
                
if __name__ == "__main__":
    main()