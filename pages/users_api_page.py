import requests

class UsersApi:

    URL_BASE = "https://jsonplaceholder.typicode.com"

    # READ
    def get_user(self, user_id):
        return requests.get(f"{self.URL_BASE}/users/{user_id}")

    def get_all_users(self):
        return requests.get(f"{self.URL_BASE}/users")

    def get_posts_by_user(self, user_id):
        return requests.get(f"{self.URL_BASE}/users/{user_id}/posts")

    # CREATE
    def create_user(self, name, username, email):
        data = {
            "name": name,
            "username": username,
            "email": email
        }
        return requests.post(f"{self.URL_BASE}/users", json=data)

    # UPDATE completo
    def update_user(self, user_id, name, username, email):
        data = {
            "id": user_id,
            "name": name,
            "username": username,
            "email": email
        }
        return requests.put(f"{self.URL_BASE}/users/{user_id}", json=data)

    # UPDATE parcial
    def patch_user(self, user_id, fields: dict):
        return requests.patch(f"{self.URL_BASE}/users/{user_id}", json=fields)

    # DELETE
    def delete_user(self, user_id):
        return requests.delete(f"{self.URL_BASE}/users/{user_id}")