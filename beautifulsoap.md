# **BeautifulSoup – Beginner-Friendly Guide**

**BeautifulSoup** is a Python library used to read HTML content from a webpage and extract information like headings, paragraphs, links, and titles.

Hindi: BeautifulSoup website ke HTML ko read karke usme se text, links aur headings nikalne ke liye use hota hai.

## **1. Steps to use BeautifulSoup**

| Step                | What it does (Simple English)                 | Hindi (short)            |
| ------------------- | --------------------------------------------- | ------------------------ |
| 1. Import libraries | Import requests and BeautifulSoup             | Libraries import karo    |
| 2. Send request     | Get webpage HTML using requests               | Website ka HTML lo       |
| 3. Check response   | Check whether the webpage loaded successfully | Check karo page load hua |
| 4. Parse HTML       | Convert HTML into a searchable structure      | HTML ko parse karo       |
| 5. Find elements    | Search for tags like h1, p, a                 | Tags search karo         |
| 6. Extract data     | Get text or links from elements               | Data extract karo        |
| 7. Display results  | Print extracted information                   | Result print karo        |

**Are these steps same for every task?**

Mostly yes. The basic flow stays the same, but the tags, attributes, and extraction logic change depending on what you want to scrape.

Hindi: Basic process same rahega, lekin data ke hisaab se tags aur extraction code badlega.

## **2. Simple BeautifulSoup code**

Example: Extract all headings and links from a webpage.

```
import requestsfrom bs4 import BeautifulSoupurl = "https://example.com"headers = {    "User-Agent": "Mozilla/5.0"}response = requests.get(url, headers=headers, timeout=15)response.raise_for_status()soup = BeautifulSoup(response.text, "html.parser")headings = soup.find_all(["h1", "h2"])for heading in headings:    print(heading.get_text(strip=True))links = soup.find_all("a")for link in links:    print(link.get_text(strip=True), link.get("href"))
```

## **3. Parameters and functions in simple English + Hindi**

| Code / Function      | Simple English                                                  | Hindi                                                    |
| -------------------- | --------------------------------------------------------------- | -------------------------------------------------------- |
| `requests.get()`     | Sends a GET request to a website                                | Website se HTML mangta hai                               |
| `url`                | Address of the webpage                                          | Website ka address                                       |
| `headers`            | Sends extra information with the request                        | Request ke saath extra information bhejta hai            |
| `User-Agent`         | Tells the website which browser or client is making the request | Website ko batata hai request kis browser/client se aayi |
| `timeout=15`         | Waits up to 15 seconds for the response                         | Maximum 15 seconds wait karta hai                        |
| `response`           | Stores the website's response                                   | Website ka response store karta hai                      |
| `raise_for_status()` | Raises an error if HTTP response indicates failure              | Request fail ho to error deta hai                        |
| `response.text`      | Contains the HTML as text                                       | Website ka HTML text                                     |
| `BeautifulSoup()`    | Parses HTML into a searchable structure                         | HTML ko searchable structure mein convert karta hai      |
| `"html.parser"`      | Tells BeautifulSoup to use Python's built-in HTML parser        | HTML parse karne ka method                               |
| `soup.find()`        | Finds the first matching element                                | Pehla matching tag dhoondhta hai                         |
| `soup.find_all()`    | Finds all matching elements                                     | Saare matching tags dhoondhta hai                        |
| `get_text()`         | Extracts text from an element                                   | Tag ke andar ka text nikalta hai                         |
| `strip=True`         | Removes extra spaces around text                                | Text ke aage peeche ke extra spaces hatata hai           |
| `get("href")`        | Gets the link URL from an anchor tag                            | Link ka URL nikalta hai                                  |
| `for` loop           | Processes each extracted element                                | Har extracted element ko process karta hai               |

## **4. What are HTML tags?**

| Tag     | What it contains     |
| ------- | -------------------- |
| `h1`    | Main heading         |
| `h2`    | Subheading           |
| `p`     | Paragraph            |
| `a`     | Link                 |
| `title` | Webpage title        |
| `img`   | Image                |
| `div`   | Container or section |
| `li`    | List item            |

Hindi: HTML tags webpage ke content ko alag-alag sections mein organize karte hain.

## **5. How to scrape different data**

```
# Page titlesoup.find("title").get_text(strip=True)# First headingsoup.find("h1").get_text(strip=True)# All paragraphssoup.find_all("p")# All linkssoup.find_all("a")# Link URLlink.get("href")# All imagessoup.find_all("img")# Image URLimage.get("src)
```

## **6. Important concept:&#x20;**`find()`**&#x20;vs&#x20;**`find_all()`

| Function        | Meaning                     |
| --------------- | --------------------------- |
| `find("p")`     | Returns the first paragraph |
| `find_all("p")` | Returns all paragraphs      |

Hindi: find pehla match deta hai, find_all saare matches deta hai.

**Remember this flow for interviews:**

`URL → requests → HTML response → BeautifulSoup → find tags → extract data`

Hindi: Website se HTML lo, parse karo, tags search karo aur required data extract karo.
