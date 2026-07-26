#billboard site music scrap by specific date.
import requests
from bs4 import BeautifulSoup


user = input("Enter your choice date in the following format: yyyy-mm-dd \n")

url = f"https://www.billboard.com/charts/hot-100/{user}/"
header = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:153.0) Gecko/20100101 Firefox/153.0"}
respo = requests.get(url,headers = header)
conten = respo.text
soup = BeautifulSoup(conten, 'lxml')

songs = soup.find("div",class_="chart-results-list // a-become-full-width@mobile-max")


detail = songs.select("li ul li h3")

bio = [song.get_text(strip=True,separator="\n") for song in detail]
print(bio)
