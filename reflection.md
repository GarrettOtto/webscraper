### Answer the following questions

- What you built
I built a script that will check a website that I created last year. The script checks if the website is up and returns the status code and response time. In addition, I wanted to create a script that would check the website and see if there were any broken links returning any 404 errors. I created the entire script and noticed that it will only work for the page that I provide. I might implement a web crawler later to get the entire website instead of just one page
- What worked well
Everything went pretty smoothly and was great!
- What was challenging
I could not figure out why the linkValidator.py script was only getting 18 links. However, I learned what the difference between a page scraper and a web crawler was very quickly...
- How this reflects your growth in Bash/Python
This simply shows how I have improved in my syntax and understanding of what can be done and automated. At first, I would have manually went to my website and clicked on all of these links. However, now I am able to run this script and get a report automatically!
- If you used any AI tools, briefly describe how (not what you prompted)
Used AI in a few places. Here are them all:
* with requests.Session() as session:       # The intention of this was to make the request more efficient instead of taking forever
* [ ! -d "finalprojectVENV" ] && python3 -m venv finalprojectVENV       # Creating the virtual environment if it doesn't already exist
* source finalprojectVENV/Scripts/activate 2>/dev/null || source finalprojectVENV/bin/activate      # This will attempt to activate the Windows version (and fail silently using `2>/dev/null`) before trying the Mac/Linux version

### Link your video demonstration/overview
https://www.loom.com/share/688ae1948d114934bc22c6d50d574866