import sys
import requests

# function to fetch html from given url
def get_html(url):
    try:
        response = requests.get( url, headers={"User-Agent": "Mozilla/5.0"}, timeout=15)
        if response.status_code != 200:
            print("page is not loading ")
            sys.exit(1)
        return response.text
    except:
        print("Failed to fetch the page.")
        sys.exit(1)


# to get the title from html page
def title_of_page(html):
    start = html.find("<title>")
    if start == -1:
        return "title is not available "
    
    end = html.find("</title>", start)
    if end == -1:
        # return " -1"
        return "title is not availablle"
    title = html[start + len("<title>"):end]
    if title:
        return title
    else:
        return "title is not available"

def main_body_text(html):
    clean_text = ""

    s_index = html.lower().find("<body")   
     
    if s_index == -1:
        return "no body "
    body_end = html.lower().rfind("</body>")     
    if body_end == -1 or body_end <= s_index:
        content_in_body = html[s_index:]
    else:
        content_in_body = html[s_index:body_end]
        
    i = 0

    length_of_content = len(content_in_body)
    while (i < length_of_content):
        if content_in_body[i] == "<":
            while (i < length_of_content and content_in_body[i] != ">"):
                i += 1
            if i < length_of_content:
                i += 1
        else:
            clean_text += content_in_body[i]
            i += 1

    # removing extra spaces
    lines = clean_text.splitlines()
    final_lines = []
    for line in lines:
        line = line.strip()
        if line:
            final_lines.append(line)
    final_body =  " ".join(final_lines)
    return final_body

# to get all links from html
def All_links_to_page(html):
    links = []
    c_index = 0


    while True:
        c_index = html.find('href="', c_index)
        if c_index == -1:
            break

        start = c_index + len('href="')
        end = html.find('"', start)
        if end == -1:
            break
        link = html[start:end]


        if link and not link.startswith("#"):
            links.append(link)
        c_index = end
    return links


def count_words(body):
    body = body.lower()
    words = {}
    current_word = ""

    for char in body + " ":
        if char.isalnum():
            current_word += char
        else:
            if current_word:
                if current_word in words:
                    words[current_word] += 1
                else:
                    words[current_word] = 1
                current_word = ""
    return words

def main():
    if len(sys.argv) != 2:
        print("Usage: python script.py <URL>")
        sys.exit(1)
    url = sys.argv[1].strip()
    html = get_html(url)

    print("  ")

    print("Title of the Page :")
    print(title_of_page(html))

    print("  ")
    print("Body content of the page:")
    print(main_body_text(html))
    print(" ")


    print("URLs that page is links to ")
    links = All_links_to_page(html)
    # print(links)
    for link in links:
        print(link)



if __name__ == "__main__":
    main()