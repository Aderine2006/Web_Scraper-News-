import requests #Purpose: Imports the requests library.So you can send HTTP requests (like GET, POST) to websites and retrieve web pages (HTML content) directly from Python.
from bs4 import BeautifulSoup # Purpose: Imports the BeautifulSoup class from the bs4 module.
# So you can parse and extract data (like headlines, links, images) from the HTML content of a webpage.

# Target URL (BBC News)
URL = "https://www.bbc.com/news"

# Send GET request to fetch page
response = requests.get(URL)
if response.status_code != 200:
    # HTTP status code (like 200 for success)
    print("Failed to fetch the news page.")
    exit()

# Parse HTML using BeautifulSoup
soup = BeautifulSoup(response.text, "html.parser")

# Extracting headlines (BBC uses h3 for many headline sections)
headline_tags = soup.find_all(['h3', 'h2'])  # Include h2 just in case. It depends upon you of what tags you want to scrape.I love h3 and h2 tags because they are commonly used for headlines.

# Store unique cleaned headlines
headlines = []
seen = set()  # a set to track duplicates, ensuring you don’t repeat the same headline twice. These are the edge cases that you need to handle while scraping.

for tag in headline_tags: #loops through each HTML <h2> or <h3> tag found earlier.
    headline = tag.get_text(strip=True)  # Extracts the text inside the tag, removing extra spaces or newlines. Example: <h3> Emergency alert to hill stations </h3> → "Emergency alert to hill stations "
    if headline and headline not in seen:
        seen.add(headline)  #Ensures the headline is not empty,Ensures it's not a duplicate
        headlines.append(headline)

# Save nicely formatted headlines to a text file
with open("headlines.txt", "w", encoding="utf-8") as file: # Opens a file named "headlines.txt" in write mode, encoding it in UTF-8 to handle special characters.
    file.write("Top News Headlines from BBC News\n")
    file.write("=" * 40 + "\n\n")# Adds a title and a separator line for better readability.
    for idx, headline in enumerate(headlines, start=1):
        file.write(f"{idx:02d}. {headline}\n")

print(f"{len(headlines)} clean headlines saved to 'headlines.txt'")# Prints the number of unique headlines saved to the file.
# This is a simple news scraper that fetches headlines from BBC News and saves them to a text file.
# You can modify the URL and tags to scrape headlines from other news websites as well. 

# Make sure to respect the website's robots.txt and terms of service when scraping.I hope you find this code useful for your scraping projects!
# Happy scraping! 😊
