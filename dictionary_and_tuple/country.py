# Question: Population Data Management System

# Write a Python program to manage the population data of different countries using a dictionary. The program should allow users to add, remove, query, and display population information.
# Initial Dataset
# The program should start with the following population data (in crores):
# China: 143
# India: 136
# USA: 32
# Pakistan: 21
# Program Requirements
# Add a Country
# Ask the user to enter the name of a country and its population.
# If the country already exists in the dataset, display a message and terminate the operation.
# Otherwise, add the new country and population to the dictionary and display all data.
# Remove a Country
# Ask the user to enter the country name to remove.
# If the country does not exist in the dataset, display a message.
# Otherwise, remove the country from the dictionary and display the updated dataset.
# Query Population
# Ask the user to enter a country name.
# If the country exists, display its population.
# If not, show an error message.
# Print All Data
# Display all countries and their populations stored in the dictionary.
# Main Program
# Ask the user to choose an operation:
# add, remove, query, or print
# Based on the user input, call the appropriate function.

population_data = {
    "China": 143,
    "India": 136,
    "USA": 32,
    "Pakistan": 21
}
def add_country():
     country =  input("Enter name of the country you want to add: ")
     country = country.lower()
     if country in population_data:
         print("Country already exists in the dataset.")
     else:
        population = float(input("Enter population of the country in crores: "))
        population_data[country] = population
        print(f"Country {country} added successfully.")
        
def remove_country():
    country = input("Enter name of the country you want to remove: ")
    country = country.lower()
    if country in population_data:
        del population_data[country]
        print(f"Country {country} removed successfully.")
    else:
        print("Country does not exist in the dataset.")
        
def query_population():
    country = input ("Enter name of the country you want to query: ")
    country = country.lower()
    if country in population_data:
        print(f"The population of {country} is {population_data[country]} crores.")
    else:
        print("Country does not exist in the dataset.")
        
def print_all_data():
    print("Population Data of Countries:")
    for country, population in population_data.items():
        print(f"{country.capitalize()}: {population} crores")
        
def main():
    while True:
        print("\n Choose an operation: add, remove, query, print, or exit")
        operation = input("Enter your choice: ").lower()
        if operation == "add":
            add_country()
        elif operation == "remove":
            remove_country()
        elif operation == "query":
            query_population()
        elif operation == "print":
            print_all_data()
        elif operation == "exit":
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")
                        
                        
if __name__ == "__main__":
   main()
     
     