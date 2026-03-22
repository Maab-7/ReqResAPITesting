import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

class UsersAPI:

    def get_users(self):
        return requests.get(f"{BASE_URL}/users")

    def get_user(self, user_id):
        return requests.get(f"{BASE_URL}/users/{user_id}")

    def create_post(self, title, body, user_id):
        payload = {"title": title, "body": body, "userId": user_id}
        return requests.post(f"{BASE_URL}/posts", json=payload)

    def update_post(self, post_id, title, body, user_id):
        payload = {"id": post_id, "title": title, "body": body, "userId": user_id}
        return requests.put(f"{BASE_URL}/posts/{post_id}", json=payload)

    def delete_post(self, post_id):
        return requests.delete(f"{BASE_URL}/posts/{post_id}")