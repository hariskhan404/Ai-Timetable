from generate_population import create_random_schedule

POPULATION_SIZE = 10

population = []

print("\nGenerating Population...\n")

for i in range(POPULATION_SIZE):

    classes = create_random_schedule()

    chromosome = {
        "id": i + 1,
        "classes": classes
    }

    population.append(chromosome)

    print(
        f"Solution {i+1} "
        f"=> Scheduled Classes: {classes}"
    )

print("\n====================")
print("POPULATION CREATED")
print("====================")

best = max(
    population,
    key=lambda x: x["classes"]
)

print("\nBest Solution")
print(best)