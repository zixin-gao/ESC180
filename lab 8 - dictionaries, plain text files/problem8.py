import urllib.request
import ssl
import re

# Create an unverified SSL context
ssl_context = ssl.create_default_context()
ssl_context.check_hostname = False
ssl_context.verify_mode = ssl.CERT_NONE

def search_result(keyword):
    # Open the URL and read the response with SSL context to skip verification
    f = urllib.request.urlopen(f"https://ca.search.yahoo.com/search?p={keyword}&fr=yfp-t&fp=1&toggle=1&cop=mss&ei=UTF-8", context=ssl_context)
    page = f.read().decode("utf-8")
    f.close()
    
    match = re.search(r'About\s+([\d,]+)\s+search results', page, re.IGNORECASE)
    
    # Check if a match was found
    if match:
        return int(match.group(1).replace(",", ''))
    return None

# search_result("engineering+science")

def choose_variant(variants):
    res = {}
    for keyword in variants:
        search_word = urllib.parse.quote(keyword)
        res.update({keyword:search_result(search_word)})
    
    print(res)
    sorted_res = sorted(res.items(), key=lambda item:item[1], reverse=True)
    print(sorted_res)
    return sorted_res[0][0]

print(choose_variant(["top ranked school uoft", "top ranked school waterloo"]))