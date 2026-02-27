import requests
import datetime
import os
import sys

# Getting a list of URLs to check (working site (Google), non-working site/page, and my site that we are testing)
urlsToCheck = [
    "https://pickles4life.org",
    "https://www.google.com",
    "https://pickles4life.org/this-page-does-not-exist"
]

# Creating a directory and file for logging / output
outputDir = "output"
outputFile = os.path.join(outputDir, "siteReport.txt")

# Function to check the site
#   Checks for status code and response time
#   Returns a dictionary with the results
def checkSite(url):
    try:
        # Getting overall duration time for the request
        startTime = datetime.datetime.now()
        response = requests.get(url, timeout=5)
        endTime = datetime.datetime.now()
        duration = (endTime - startTime).total_seconds()

        # Returning the results as a dictionary
        return {
            "url": url,
            "status": response.status_code,
            "time": duration,
            "alive": response.status_code == 200
        }
    
    # Error handling
    except requests.exceptions.RequestException as e:
        # Catches DNS errors, timeouts, etc.
        return {
            "url": url,
            "status": "Error",
            "time": 0,
            "alive": False
        }


# Placeholder function showcasing where the automation task will live.
def main():
    print(f"--- Starting Site Monitor for {len(urlsToCheck)} URLs ---")

    # Checking if output folder does not exist, then creating it
    if not os.path.exists(outputDir):
        os.makedirs(outputDir)

    # Empty list to hold results
    results = []

    # Checking URLs
    for url in urlsToCheck:
        print(f"Checking {url}...")
        results.append(checkSite(url))

    # Getting timestamp
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Write to file
    with open(outputFile, "a") as f:
        f.write(f"\n--- Scan Report: {timestamp} ---\n")

        for res in results:
            if res['alive']:
                statusIcon = "[Success]"
            elif res['status'] == 404:
                statusIcon = "[404]"
            else:
                statusIcon = "[Failure]"
        
            # Formatting
            line = f"{statusIcon} URL: {res['url']} | Status: {res['status']} | Speed: {res['time']:.4f} seconds\n"

            # Writing the line to the file and printing to the console
            f.write(line)
            print(line.strip())

    print(f"\nSuccess! Results saved to {outputFile}")

if __name__ == "__main__":
    main()
