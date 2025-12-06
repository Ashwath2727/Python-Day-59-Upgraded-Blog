import requests

class Post:

    def __init__(self):
        self.post_url = "https://api.npoint.io/00b23b65247a891e7d9e"

    def get_all_posts(self):
        response = requests.get(self.post_url)

        return response.json()

    def get_post(self, post_id):
        response = requests.get(f"{self.post_url}/{post_id}")

        return response.json()
