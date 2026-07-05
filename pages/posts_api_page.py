import requests

class PostsApi:

    URL_BASE = "https://jsonplaceholder.typicode.com"

    def get_post(self, post_id):
            return requests.get(
                f"{self.URL_BASE}/posts/{post_id}"
            )
    
    def get_all_post(self):
            return requests.get(
                f"{self.URL_BASE}/posts"
            )
    
    def create_post(self, title, body, userId):
           data = {
                  "title":title, "body": body, "userId":userId
                  }
           return requests.post(
                  f"{self.URL_BASE}/posts", json = data
           )
