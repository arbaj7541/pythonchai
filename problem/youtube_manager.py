import json

def load_video():
    try:
        with open('youtube.txt', 'r') as file:
            content = file.read().strip()
            return json.loads(content) if content else []
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Error: Invalid JSON format in youtube.txt")
        return []

def save_data_helper(videos):
    with open('youtube.txt', 'w') as file:
        json.dump(videos, file, indent=4)

def list_all_videos(videos):
    if not videos:
        print("No videos available.")
    else:
        for index, video in enumerate(videos, start=1):
            print(f"{index}. {video['name']} - {video['time']}")

def add_video(videos):
    name = input("Enter video name: ")
    time = input("Enter the time: ")
    videos.append({'name': name, 'time': time})
    save_data_helper(videos)
    print("Video added successfully!")

def update_video(videos):
    print("Update feature coming soon.")

def delete_video(videos):
    print("Delete feature coming soon.")

def main():
    videos = load_video()
    while True:
        print("\nYouTube Manager | Choose an option:")
        print("1. List all YouTube videos")
        print("2. Add a YouTube video")
        print("3. Update a YouTube video")
        print("4. Delete a YouTube video")
        print("5. Exit the app")

        choice = input("Enter your choice: ")

        match choice:
            case '1':
                list_all_videos(videos)
            case '2':
                add_video(videos)
            case '3':
                update_video(videos)
            case '4':
                delete_video(videos)
            case '5':
                print("Exiting the app. Goodbye!")
                break
            case _:
                print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
