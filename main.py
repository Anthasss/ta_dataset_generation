from src.text_scrapping.scrape_text import scrape_text

def main():
  # scrape the text from the article
  article = scrape_text("https://regional.kompas.com/read/2026/05/03/200907278/kapal-dinas-perikanan-dan-kelautan-kupang-tenggelam-6-selamat-1-masih")
  print(article)

  # summarize the article using llm

  # generate complaints based on the article
    
if __name__ == "__main__":
  main()
