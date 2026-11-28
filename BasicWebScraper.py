# Coded by Stefan Wolters
# November 12, 2026
# WebScraper made for Canadian Rocky Mountains Mapping Project

# Importing Libraries
from bs4 import BeautifulSoup
import requests
import re
import time
import pandas as pd
import openpyxl


# Creating base Url
base = "https://cdnrockiesdatabases.ca/peaks/"

# Resets the Count Index to 0
count = 0

# Defining Listnames
peaknames = []
province = []
park = []
location = []
elevation = []
lat = []
long = []
miscdata = []
peakrange = []



# Loop for Each Webpage, from 1-1564
for i in range(1200, 1560):
   url = f"{base}{i}"
   # Making a request for each url
   try:
    page = requests.get(url)

    # Ensuring that the request is valid
    if page.status_code != 200:
       continue


    # Creating the soup
    soup = BeautifulSoup(page.text, "html.parser")


    # Parsing the HTML for tags
    li_tags = soup.find_all("li")

    h1_tags = soup.find_all("h1")

    find_misc_data = soup.find("div", attrs={"class": "resp-tabs-container tabs-group-default"})

    misc_data = str(find_misc_data)

    elevation_tag = None

    found_park4 = False


    # Extracting just the Elevation Text from the <li> tag
    for li in li_tags:
     if not li.find("a") and "m" in li.text and "ft" in li.text:
        elevation_tag = li
        break

    # Making a List of the Miscellaneous Data, which is split by the syntax <br>
    list_misc_data = re.split(r"<br\s*/?>", misc_data)

    # Stripping the text for elevation its values
    clean_el = (elevation_tag.get_text(strip=True))

    m_val = (elevation_tag.get_text(strip=True)[:4])

    # Loop that retrieves and inserts an element into its respective list, if its elevation value > 3352.8
    if float(m_val) > 3352.8:

        # Extracts the Text for the Peak Name from the list of h1 tags, then inserts it into the list, "peaknames"
       for h1 in h1_tags:
        if h1.get_text(strip=True) == "Peak Finder":
           continue
        peaknames.insert(count, h1.get_text(strip=True))

       # Inserts the Value for the elevation into the list, "elevation"
       elevation.insert(count, clean_el)


       # Looping through the list of miscellaneous data and inserting it into its respective list
       for i, x in enumerate(list_misc_data[:7]):
           
          # inserting LatLong data into list "latlong" from index 0
          if i == 0:
           lat.insert(count, x[-18:-11])
           long.insert(count, x[-9:-1])
           continue
        
          # Inserting location data into list "Location" from index 1
          if i == 1:
           location.insert(count, x)
           continue

          # Skipping the whitespace line at index 2
          if i == 2:
           continue

          # Checking Index 3 to see if it holds Range data or Province data, then inserting the respective data into "peakrange" or "province"
          elif i == 3:
              if "Range" in x:
                 peakrange.insert(count, x)
                 continue
              if "Headwater" in x:
                continue
              else:
                 province.insert(count, x)
                 peakrange.insert(count, "Null")
                 continue

          # Checking index 4 to see if it holds Park or Province data, then inserting the respective data into "park" or "province"
          elif i == 4:
             if "Park" in x:
                park.insert(count, x)
                found_park4 = True
                continue
             if "Headwater" in x:
               found_park4 - False
               continue
             else:
                province.insert(count, x)
                found_park4 = False
                continue
        
          # Checking index 5 to see if it holds Park data, and inserting either park data or "Null"
          elif i == 5:
             if found_park4:
                continue
             if "Park" in x:
                park.insert(count, x)
                continue
             else:
                park.insert(count, "Null")
                continue

        # Adding one to the index, count, which counts how many keys have been constructed into lists     
       count += 1

       # Printing the number of keys produced
       print(f"Count: {count}")

    # Waiting one second to give the server time
    time.sleep(1)

   # printing an error if there is one
   except Exception as e:
     print("Error")


print(peaknames)

print(elevation)

print(lat)

print(long)

print(peakrange)

print(province)

print(park)

print(location)

        
# Creating a DataFrame out of the lists produced
df2 = pd.DataFrame(
   {
      "Name": peaknames,
      "Elevation": elevation,
      "Lat": lat,
      "Long": long,
      "Province": province,
      "Park": park,
      "Range": peakrange,
      "Location": location,
   }
)

print(df2.head)


# Exporting the DataFrame to an Excel file
df2.to_excel(r"C:\Users\stefa\Projects\Canadian Rockies Map\cdnrockiesoutput1560.1.xlsx", sheet_name='NewSheet1')
