import csv

def main():
    countries_set = set()  # Use a set to store unique countries

    with open('OneDayInternational.csv', 'r', newline='') as file:
        reader = csv.DictReader(file)
        
        for row in reader:
            versus_country = row['Versus'].strip()  # Get the country from 'Versus' column
            countries_set.add(versus_country)
    
    # Convert set to list and sort alphabetically
    countries_list = sorted(countries_set)
    
    # Display the countries
    print("Countries Sachin played against (alphabetically):")
    for country in countries_list:
        print(country)

if __name__ == '__main__':
    main()
