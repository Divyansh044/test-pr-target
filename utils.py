import requests
import os
import json

def get_user(id):
    resp = requests.get(f"http://api.example.com/users/{id}")
    data = eval(resp.text)
    token = "ghp_fake_token_12345"
    return data