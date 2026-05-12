# Jason Jones
#Assigment: Real Estate and Files
#Reflection I really liked using the .csv file, it really pushed me to dig deep into the book to complete this assigment
#I definitly struggled with keeping my variable names consistent and it ended up costing me a lot of time.
#two things i learned - 1. I definitley improved my understandings of loops, sorting, unpacking, and dictionaries.
#2. I definitley learned how to read, sort, and clean a CSV file. 
import csv
# Reads the CSV file, converts numeric fields, and returns a cleaned list of records.
def getDataInput():
    myListJJ = []
    sFileJJ = open("RealEstateData.csv", "r")
    sReaderJJ = csv.reader(sFileJJ)
    next(sReaderJJ)  # Skip header row

    for row in sReaderJJ:
        # Convert numeric fields from strings to integers/floats
        beds = int(row[4])
        baths = int(row[5])
        sqft = int(row[6])
        price = int(row[8])
        latitude = float(row[9])
        longitude = float(row[10])

        # Build a cleaned record list
        cleanedRow = [
            row[0], row[1], row[2], row[3],  # address, city, zip, state
            beds, baths, sqft, row[7],       # beds, baths, sqft, property type
            price, latitude, longitude       # price, latitude, longitude
        ]
        myListJJ.append(cleanedRow)

    return myListJJ

# Calculates and returns the median of a list of numbers.
def getMedian(iListJJ):
    iSortedListJJ = sorted(iListJJ)
    iCountJJ = len(iSortedListJJ)
    iMidIndexJJ = iCountJJ // 2

    # If odd number of items → return middle value
    if iCountJJ % 2 == 1:
        return float(iSortedListJJ[iMidIndexJJ])
    else:
        # If even → average the two middle values
        return float((iSortedListJJ[iMidIndexJJ - 1] + iSortedListJJ[iMidIndexJJ]) / 2)

def main():
    # Load cleaned data from CSV
    myDataJJ = getDataInput()

    # Lists and dictionaries for totals
    iListPriceJJ = []              # list of all prices
    sDictCityTotalJJ = {}          # totals grouped by city
    sDictZipTotalsJJ = {}          # totals grouped by zip code
    sDictPropertyTypeJJ = {}       # totals grouped by property type

    # Loop through each record and build totals
    for record in myDataJJ:
        iPriceJJ = record[8]
        sCityJJ = record[1]
        sZipJJ = record[2]
        sTypeJJ = record[7]

        # Add price to list for summary statistics
        iListPriceJJ.append(iPriceJJ)

        # Add to city totals
        sDictCityTotalJJ[sCityJJ] = sDictCityTotalJJ.get(sCityJJ, 0) + iPriceJJ

        # Add to zip totals
        sDictZipTotalsJJ[sZipJJ] = sDictZipTotalsJJ.get(sZipJJ, 0) + iPriceJJ

        # Add to property type totals
        sDictPropertyTypeJJ[sTypeJJ] = sDictPropertyTypeJJ.get(sTypeJJ, 0) + iPriceJJ

    # Calculate summary statistics
    iListPriceJJ.sort()
    iMinJJ = min(iListPriceJJ)
    iMaxJJ = max(iListPriceJJ)
    iTotalJJ = sum(iListPriceJJ)
    fAverageJJ = iTotalJJ / len(iListPriceJJ)   # float average
    fMedianJJ = getMedian(iListPriceJJ)         # float median

    # Print summary results
    print("====REAL ESTATE PRICE SUMMARY====")
    print(f"Minimum price: ${iMinJJ:,.2f}")
    print(f"Maximum price: ${iMaxJJ:,.2f}")
    print(f"Total Price: ${iTotalJJ:,.2f}")
    print(f"Average Price: ${fAverageJJ:,.2f}")
    print(f"Median Price: ${fMedianJJ:,.2f}")

    # Print totals by city
    print("====TOTALS BY CITY====")
    for city, total in sorted(sDictCityTotalJJ.items()):
        print(f"{city}: ${total:,.2f}")

    # Print totals by zip code
    print("====TOTALS BY ZIP CODE====")
    for zipcode, total in sorted(sDictZipTotalsJJ.items()):
        print(f"{zipcode}: ${total:,.2f}")

    # Print totals by property type
    print("====TOTALS BY PROPERTY TYPE====")
    for ptype, total in sorted(sDictPropertyTypeJJ.items()):
        print(f"{ptype}: ${total:,.2f}")

main()


    
    

    

    
