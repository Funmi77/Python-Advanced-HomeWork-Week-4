def calculate_total_population(population_data_list):
  """
  Calculates the total population from a list of country dictionaries.
  Each dictionary must have a 'population' key with a numeric string or integer.
  """
  total = 0
  for entry in population_data_list:
      # Convert population string to integer and add to total
      total += int(entry["population"])
  return total

# Data representing different countries and their populations
populations = [
  {'country': "France", "population": "60000000"},
  {'country': "Spain", "population": "50000000"},
  {'country': "USA", "population": "30000000"},
  {'country': "Australia", "population": "25000000"},
  {'country': "Canada", "population": "38000000"},
]

# Calculate the total population using the function defined above
total_population = calculate_total_population(populations)

# Format the total population with commas for better readability
formatted_total = f"{total_population:,}"

# Display the results
print(f"The total population is {formatted_total} people.")
