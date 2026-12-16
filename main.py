from dataclasses import dataclass, field
from itertools import count

SPECIES = {
    "herbivore": {
        "start_count": 5, "max_age": 50, "random_death": 0.01,
        "food_chance": 0.99, "reproduction_chance": 0.80,
    },
    "omnivore": {
        "start_count": 1, "max_age": 60, "random_death": 0.01,
        "food_chance": 0.97, "reproduction_chance": 0.60,
    },
    "carnivore": {
        "start_count": 2, "max_age": 70, "random_death": 0.01,
        "food_chance": 0.95, "reproduction_chance": 0.40,
    },
}

START_PREFERENCES = {
    "temperature": 25,
    "humidity": 65,
    "oxygen": 21
}

id_counter = count(1)

@dataclass
class Organism:
    diet: str
    preferences: dict = field(default_factory=lambda: dict(START_PREFERENCES))
    age: int = 0
    alive: bool = True
    cause_of_death: str = ""
    parents: list = field(default_factory=list)
    inbreeding: int = 0
    id: int = field(default_factory=lambda: next(id_counter))

    def checkrandomSurvival(self, env):
        if not self.alive:
            return

        species_data = SPECIES[self.diet]
        max_age = species_data["max_age"]


        if random.random() < species_data["random_death"]:
            self.die("random_accident")
            return


        age_death_chance = ((self.age / max_age) ** 7) * 0.5
        if random.random() < age_death_chance:
            self.die("old_age")


    def getEaten(self, predator)
        self.die(f"eaten by predator with id: {predator.id}")
    
    def die(self, cause):
        self.alive = False
        self.cause_of_death = cause

    def tryToGetFood(self, env):
        if self.diet == "herbivore":
         

        
        if self.diet == "carnivore":
     
            pass
        if self.diet == "omnivore":
    
            pass


    def isRelatedTo(self, other):
        pass

    def mutate(self):
        pass

    def getDiffrencesFromEnv(self, env):
        pass


@dataclass
class Environment:
    temperature: float = 25.0
    humidity: float = 65.0
    oxygen: float = 21.0
    land_availability: float = 90.0
    plant_food: float = 10000.0
    food_regeneration: float = 3000.0
    disaster_chance: float = 0.001
    max_food_capacity: float = 10000.0
    turn: int = 0
    active_event: str | None = None
    event_history: list = field(default_factory=list)

    def playTurn(self):
        pass

    def updateStatsGradually(self):
        pass

    def updateStatsManually(self, stats):
        pass

    def triggerRandomEvent(self):
        pass

    def regenerateFood(self):
        pass

    def getMaxFoodFromLand(self):
        pass

    def consumePlantFood(self, amount):
        pass


@dataclass
class WorldEngine:
    all_organisms: list = field(default_factory=list)
    environment: Environment

    def playTurn():
        pass

# def create_population():
#     population = []
#     for diet in SPECIES:
#         for _ in range(SPECIES[diet]["start_count"]):
#             population.append(Organism(diet))
#     return population

# if __name__ == "__main__":
#     population = create_population()
#     print(f"Total organisms: {len(population)}")

#     for diet in SPECIES:
#         print(f"\n{diet.upper()} (max age {SPECIES[diet]['max_age']})")
#         for organism in population:
#             if organism.diet == diet:
#                 print(f"  #{organism.id}  age {organism.age}  preferences {organism.preferences}")
