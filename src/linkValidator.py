# This script will check for all broken links
import requests
from bs4 import BeautifulSoup
import os
import sys
from urllib.parse import urljoin

# Creating a directory and file for logging / output
targetUrl = "https://pickles4life.org"
outputDir = "output"
outputFile = os.path.join(outputDir, "linkReport.txt")

def checkLink(session, url):
    try:
        # Doing a 'HEAD' request to check link status
        response = session.head(url, timeout=5, allow_redirects=True)

        # If HEAD fails, try GET
        if response.status_code == 400:
            response = session.get(url, timeout=5)

        # Returning status code and alive status
        return response.status_code, response.status_code < 400
    # Error handling
    except requests.exceptions.RequestException:
        return "Error", False
    
def main():
    print(f"--- Starting Link 404 Detector for {targetUrl} ---")

    # Checking if output folder does not exist, then creating it
    if not os.path.exists(outputDir):
        os.makedirs(outputDir)

    # Getting the page HTML
    try:
        response = requests.get(targetUrl, timeout=10)
    # Error handling
    except Exception as e:
        print(f"Error: Could not retrieve the target URL: {e}")
        return
    
    # Parsing the HTML to find all links
    soup = BeautifulSoup(response.text, 'html.parser')
    links = soup.find_all('a')

    # Getting unique links
    uniqueLinks = set()

    for link in links:
        href = link.get('href')
        # Skipping empty, emails, phone numbers, and anchor links
        if href and not href.startswith('#') and not href.startswith('mailto:') and not href.startswith('tel:'):
            # Getting url
            fullUrl = urljoin(targetUrl, href)
            # Adding to set of unique links
            uniqueLinks.add(fullUrl)
    
    print(f"Found {len(uniqueLinks)} unique links to check. Checking now...")

    # Checking all links
    results = []

    # Used AI for this:
    # Creating a session to make requests more efficient
    with requests.Session() as session:
        # Pretending to be a browser so we don't get blocked
        session.headers.update({'User-Agent': 'Pickles4Life-Monitor/1.0'})

        # Checking each link
        for url in uniqueLinks:
            print(f"Scanning: {url}...")
            # Checking the link
            code, alive = checkLink(session, url)
            # Storing the result
            results.append((url, code, alive))

    # Writing results to output file
    with open(outputFile, "w") as f:
        f.write(f"--- Link 404 Report for {targetUrl} ---\n")
        f.write(f"Total Links Checked: {len(results)}\n\n")

        brokenCount = 0
        for url, code, alive in results:
            if not alive:
                f.write(f"[BROKEN] {code} - {url}\n")
                brokenCount += 1
            else:
                f.write(f"[OK] {code} - {url}\n")
            
        # Writing to file and printing to console
        f.write(f"\nSummary: {brokenCount} broken links found out of {len(results)} total links.\n")
        print(f"Done: {brokenCount} broken links found. Report saved to {outputFile}")

if __name__ == "__main__":
    main()