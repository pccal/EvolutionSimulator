from dataclasses import dataclass, field
from itertools import count
import random
import time

SPECIES = {
    "herbivore": {
        "start_count": 500, "max_age": 50, "random_death": 0.005,
        "food_chance": 0.99, "reproduction_chance": 0.80,
    },
    "omnivore": {
        "start_count": 100, "max_age": 60, "random_death": 0.005,
        "food_chance": 0.97, "reproduction_chance": 0.60,
    },
    "carnivore": {
        "start_count": 50, "max_age": 70, "random_death": 0.005,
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

    def checkSurvival(self, env) -> bool: ### False if died

        species_data = SPECIES[self.diet]
        max_age = species_data["max_age"]

        if random.random() < species_data["random_death"]:
            self.die("random_accident")
            return False

        age_death_chance = ((self.age / max_age) ** 7) * 0.5
        if random.random() < age_death_chance:
            self.die("old_age")
            return False

        self.age += 1
        return True

    
    def die(self, cause: str) -> None:
        self.alive = False
        self.cause_of_death = cause

    def tryToGetFood(self, env):
        if self.diet == "herbivore":
            pass
        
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
    alive_organisms: list = field(default_factory=list[Organism])
    dead_organisms: list = field(default_factory=list[Organism])

    def startEnvironment(self) -> None:

        for current_species in SPECIES:
            count = 0
            for i in range(SPECIES[current_species]["start_count"]):
                self.alive_organisms.append(Organism(current_species))
                count += 1
            
            print(f"Created {count} of {current_species}.")

    def playTurn(self) -> None:
        self.turn += 1
        for organism in list(self.alive_organisms):

            if not organism.alive:
                continue

            survived = organism.checkSurvival(self)
            if not survived:
                self.dead_organisms.append(organism)
                self.alive_organisms.remove(organism)

        self.showOrganisms()

    def showOrganisms(self):
        print(f"TURN {self.turn}")
        print("="*30)
        for current_species in SPECIES:
            number_of_organisms = sum(1 for o in self.alive_organisms if o.diet == current_species)
            print(f"Current number of {current_species}s: {number_of_organisms}")
        print("-"*30)
        died_by_random = sum(1 for o in self.dead_organisms if o.cause_of_death == "random_accident")
        died_by_old_age = sum(1 for o in self.dead_organisms if o.cause_of_death == "old_age")
        died_by_starvation = sum(1 for o in self.dead_organisms if o.cause_of_death == "starvation")
        print(f"{died_by_old_age} organisms died from old age.")
        print(f"{died_by_starvation} organisms died from starvation.")
        print(f"{died_by_random} organisms died from random accidents.")
        print("="*30)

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

environment = Environment()
environment.startEnvironment()
while True:
    environment.playTurn()
    time.sleep(0.2)