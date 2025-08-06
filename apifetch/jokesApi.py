import requests

def joeks_free_api():
    url = "https://api.freeapi.app/api/v1/public/randomjokes"
    response = requests.get(url)
    data = response.json()
     
    if data["success"] and "data" in data:
        jokes_list = data["data"]["data"]
        
        if jokes_list:
            joke = jokes_list[0]
            jokes_id =joke["id"]
            jokes_categories = joke["categories"]
            jokes_content = joke["content"] 
            return jokes_id, jokes_categories, jokes_content       
        else:
            raise Exception("no jokes found")
       
       
            
    else:
        raise Exception("Api call faild with status")
        
def main():
   
    try:
        jokes_id, jokes_categories, jokes_content = joeks_free_api()
        print(f"Id: {jokes_id} \n Category: {jokes_categories} \n Content: {jokes_content}")
    except Exception as e:
        print(str(e))
if __name__ == "__main__":
    main()