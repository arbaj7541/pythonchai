import sqlite3

conn = sqlite3.connect("youtubee.db")

corr = conn.cursor()

corr.execute('''
              CREATE TABLE IF NOT EXISTS videos(
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                time TEXT NOT NULL 
              )
        ''')

def load_videos():
    pass
    
    
def list_video():
    corr.execute("SELECT * FROM videos ")
    for row in corr.fetchall():
        print(row)

def Add_video(name , time):
    corr.execute("INSERT INTO videos (name, time ) VALUES (?, ?)", (name, time))
    conn.commit()
 
def update_video(video_id, new_name, new_time):
    corr.execute("UPDATE videos SET name = ?, time = ? WHERE id = ?", (new_name, new_time, video_id))
    conn.commit()

def delete_video(video_id):
    corr.execute("DELETE FROM videos where id = ?", (video_id,))
    conn.commit()

def main():
    while True:
        print("\n youtube manager | choose option")
        print("1. list all video")
        print("2. Add video")
        print("3. update video")
        print("4. Delete video")
        print("5. exit app")
    
        choice = input("enter your choise: ")
    
        if choice == '1':
            list_video()
        elif choice == '2':
            name = input("enter the video name: ")
            time = input("enter the duration of video: ")
            Add_video(name, time)
        elif choice == '3':
            video_id = input("enter the video id: ")
            name = input("enter the video name: ")
            time = input("enter the duration of video: ")
            update_video(video_id, name, time)
        elif choice == '4':
            video_id = input("enter the video to delet: ")
            delete_video(video_id, name, time)
        elif choice == '5':
            print("exit____")
            break
        else:
            print("invalid details try again ")
    
    conn.close()        
            
            
if __name__ == '__main__':
    main()