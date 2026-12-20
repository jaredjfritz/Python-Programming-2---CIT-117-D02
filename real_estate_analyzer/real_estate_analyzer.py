# Jared Fritz
# Real Estate Analyzer
# I liked figuring out how to format all of the data correctly in this assignment. On my last assignment I recieved feedback about
# my output not being properly lined up so I played around with that in this assignment
#
# I struggled a lot with properly storing the data in dictionaries/lists from the CSV file. I kept getting type errors but I
# eventually figured everything out.
#
# I used 3 dictionaries: one for the cities, one for the type of property, and one for the zipcodes. This made it easy to match
# up the prices to each key.
#
# I learned 1. (even though I didn't end up using it) how to store lists within dictionaries, and 2. I learned
# how to properly extract data from a CSV file.
import csv


def main():
    lPricesJF = []
    dictCityPricesJF = {}
    dictTypePricesJF = {}
    dictZipPricesJF = {}
    
    lDataJF = getDataInput("RealEstateData.csv")

    for entryJF in lDataJF:
        fPriceJF = float(entryJF[8])
        lPricesJF.append(fPriceJF)
        #using the get method to set a default value if the key doesn't already exist
        dictCityPricesJF[entryJF[1]] = dictCityPricesJF.get(entryJF[1], 0.0) + fPriceJF
        dictTypePricesJF[entryJF[7]] = dictTypePricesJF.get(entryJF[7], 0.0) + fPriceJF
        dictZipPricesJF[entryJF[2]] = dictZipPricesJF.get(entryJF[2], 0.0) + fPriceJF

    #calculations
    fMinPriceJF = min(lPricesJF)
    fMaxPriceJF = max(lPricesJF)
    fPriceSumJF = 0
    for i in lPricesJF:
        fPriceSumJF += i
    fPriceAverageJF = fPriceSumJF/len(lPricesJF)
    fPriceMedianJF = getMedian(lPricesJF)

    #display summaries
    print("Price Summary:\n",
          f"{"Minimum":20s} {fMinPriceJF:10,.2f}\n",
          f"{"Maximum":20s} {fMaxPriceJF:10,.2f}\n",
          f"{"Total":20s} {fPriceSumJF:10,.2f}\n",
          f"{"Average":20s} {fPriceAverageJF:10,.2f}\n",
          f"{"Median":20s} {fPriceMedianJF:10,.2f}\n")

    print("Summary By City:")
    printDict(dictCityPricesJF)
    print()

    print("Summary By Property Type:")
    printDict(dictTypePricesJF)
    print()

    print("Summary By Zipcode:")
    printDict(dictZipPricesJF)


def getDataInput(_sFileNameJF):
    _lDataJF = []
    with open(_sFileNameJF, "r") as _fileJF:
        _csvDataJF = csv.reader(_fileJF)
        next(_csvDataJF)
        for rowJF in _csvDataJF:
            _lDataJF.append(rowJF)
        return _lDataJF


def getMedian(_lNumJF):
    _lNumJF.sort()

    if len(_lNumJF) % 2 == 0:
        return (_lNumJF[int(len(_lNumJF)/2)] + _lNumJF[int(len(_lNumJF)/2-1)])/2
    else:
        return _lNumJF[int(len(_lNumJF)/2)]


def printDict(_dictJF):
    for key in _dictJF.keys():
        print(f"{key:20s} {_dictJF[key]:20,.2f}")

#run the program
main()