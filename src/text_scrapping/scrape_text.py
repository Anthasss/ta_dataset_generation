import os
import requests
from bs4 import BeautifulSoup

def scrape_text(url) -> str:
  os.system("cls" if os.name == "nt" else "clear")

  headers = {
    "User-Agent": "Mozilla/5.0"
  }

  response = requests.get(url, headers=headers)
  soup = BeautifulSoup(response.text, "html.parser")

  # Kompas biasanya pakai class ini untuk isi artikel
  content = soup.find_all("div", class_="read__content")
  
  article_text = ""
  
  for div in content:
      paragraphs = div.find_all("p")
      for p in paragraphs:
          article_text += p.get_text() + "\n"
  
  return article_text
