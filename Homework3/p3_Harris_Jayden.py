import random
import matplotlib.pyplot as plt

class Island:
    """maintain a square grid containing prey, predators, and humans"""

    def __init__(self, n: int, prey_count: int = 0,
                 predator_count: int = 0, count_humans: int = 0) -> None:
        """create an n-by-n island and randomly place initial populations

        args:
            n: positive side length of the grid
            prey_count: initial number of prey
            predator_count: initial number of predators
            count_humans: initial number of humans

        raises:
            ValueError: if counts are negative or exceed available cells
        """
        if n <= 0 or min(prey_count, predator_count, count_humans) < 0:
            raise ValueError("Grid size must be positive and counts nonnegative")
        if prey_count + predator_count + count_humans > n * n:
            raise ValueError("More animals requested than available cells")
        self.grid_size = n
        self.grid: list[list["Animal | int"]] = [[0] * n for _ in range(n)]
        self.init_animals(prey_count, predator_count, count_humans)

    def init_animals(self, prey_count: int, predator_count: int,
                     count_humans: int) -> None:
        """register the requested animal types in distinct random cells"""
        positions = [(x, y) for x in range(self.grid_size)
                     for y in range(self.grid_size) if self.animal(x, y) == 0]
        if prey_count + predator_count + count_humans > len(positions):
            raise ValueError("Not enough empty cells")
        random.shuffle(positions)
        for animal_type, count in ((Prey, prey_count),
                                   (Predator, predator_count),
                                   (Human, count_humans)):
            for _ in range(count):
                x, y = positions.pop()
                self.register(animal_type(self, x=x, y=y))

    def clear_all_moved_flags(self) -> None:
        """allow each surviving animal to act in the next time unit"""
        for animal in self.animals():
            animal.clear_moved_flag()

    def size(self) -> int:
        """return the number of cells along one island side"""
        return self.grid_size

    def register(self, animal: "Animal") -> None:
        """place animal at its coordinates; destination must be empty"""
        if self.animal(animal.x, animal.y) != 0:
            raise ValueError("Destination is not an empty island cell")
        self.grid[animal.x][animal.y] = animal

    def remove(self, animal: "Animal") -> None:
        """remove animal if it still occupies its recorded location"""
        if self.animal(animal.x, animal.y) is animal:
            self.grid[animal.x][animal.y] = 0

    def animal(self, x: int, y: int) -> "Animal | int":
        """return occupant, 0 for empty, or -1 for out-of-bounds"""
        if 0 <= x < self.grid_size and 0 <= y < self.grid_size:
            return self.grid[x][y]
        return -1

    def animals(self) -> list["Animal"]:
        """return a snapshot of all currently registered animals"""
        return [occupant for row in self.grid for occupant in row
                if isinstance(occupant, Animal)]

    def __str__(self) -> str:
        """return the grid with (0, 0) in the lower-left corner"""
        return "\n".join(
            "  ".join(str(self.grid[x][y]) if self.grid[x][y] != 0 else "."
                      for x in range(self.grid_size))
            for y in range(self.grid_size - 1, -1, -1)
        )

    def count_prey(self) -> int:
        """return the current prey population"""
        return sum(isinstance(animal, Prey) for animal in self.animals())

    def count_predators(self) -> int:
        """return the current predator population"""
        return sum(isinstance(animal, Predator) for animal in self.animals())

    def count_humans(self) -> int:
        """return the current human population"""
        return sum(isinstance(animal, Human) for animal in self.animals())


class Animal:
    """base class for island animals that move and breed"""

    breed_time: int = 1

    def __init__(self, island: Island, x: int = 0, y: int = 0,
                 s: str = "A") -> None:
        """initialize location, symbol, movement flag, and breed timer"""
        self.island = island
        self.name = s
        self.x = x
        self.y = y
        self.moved = False
        self.breed_clock = self.breed_time

    def position(self) -> tuple[int, int]:
        """return the animal's current (x, y) coordinates"""
        return self.x, self.y

    def __str__(self) -> str:
        """return the single-character grid symbol"""
        return self.name

    def check_grid(self, type_looking_for: type = int) -> tuple[int, int] | None:
        """find the first neighboring cell of the requested exact type

        searches all eight adjacent cells
        returns None if no matching cell exists. an empty cell has type int
        """
        offsets = [(-1, 1), (0, 1), (1, 1), (-1, 0), (1, 0),
                   (-1, -1), (0, -1), (1, -1)]
        for dx, dy in offsets:
            x, y = self.x + dx, self.y + dy
            if 0 <= x < self.island.size() and 0 <= y < self.island.size():
                if type(self.island.animal(x, y)) is type_looking_for:
                    return x, y
        return None

    def move(self) -> None:
        """move once per tick into the first available neighboring cell"""
        if not self.moved:
            location = self.check_grid(int)
            if location is not None:
                self.island.remove(self)
                self.x, self.y = location
                self.island.register(self)
                self.moved = True

    def breed(self) -> None:
        """create an offspring in an adjacent empty cell when ready

        the breed clock resets only when offspring is successfully placed
        """
        if self.breed_clock <= 0:
            location = self.check_grid(int)
            if location is not None:
                self.breed_clock = self.breed_time
                offspring = type(self)(self.island, x=location[0], y=location[1])
                self.island.register(offspring)

    def clear_moved_flag(self) -> None:
        """reset the movement flag at the beginning of a tick"""
        self.moved = False

    def clock_tick(self) -> None:
        """advance the breeding clock by one simulation time unit"""
        self.breed_clock -= 1


class Prey(Animal):
    """an animal that moves and breeds but does not hunt"""

    def __init__(self, island: Island, x: int = 0, y: int = 0,
                 s: str = "O") -> None:
        """create prey at the given island location"""
        super().__init__(island, x, y, s)


class Predator(Animal):
    """an animal that eats adjacent prey or eventually starves"""

    starve_time: int = 3

    def __init__(self, island: Island, x: int = 0, y: int = 0,
                 s: str = "X") -> None:
        """create a predator and initialize its starvation clock"""
        super().__init__(island, x, y, s)
        self.starve_clock = self.starve_time

    def eat(self) -> None:
        """consume adjacent prey, move into its cell, and reset hunger"""
        if not self.moved:
            location = self.check_grid(Prey)
            if location is not None:
                prey = self.island.animal(*location)
                if isinstance(prey, Prey):
                    self.island.remove(prey)
                    self.island.remove(self)
                    self.x, self.y = location
                    self.island.register(self)
                    self.starve_clock = self.starve_time
                    self.moved = True

    def clock_tick(self) -> None:
        """advance breeding and starvation clocks; remove if starving"""
        super().clock_tick()
        self.starve_clock -= 1
        if self.starve_clock <= 0:
            self.island.remove(self)


class Human(Animal):
    """an animal that periodically hunts predators but never prey"""

    hunt_time: int = 2
    starve_time: int = 5

    def __init__(self, island: Island, x: int = 0, y: int = 0,
                 s: str = "H") -> None:
        """create a human with independent hunt and starvation clocks"""
        super().__init__(island, x, y, s)
        self.hunt_clock = self.hunt_time
        self.starve_clock = self.starve_time

    def hunt(self) -> None:
        """at each hunt interval, kill one adjacent predator if present

        a successful hunt moves the human into the predator's cell and resets the starvation clock. prey are never targeted
        """
        if self.hunt_clock > 0 or self.moved:
            return
        location = self.check_grid(Predator)
        if location is not None:
            predator = self.island.animal(*location)
            if isinstance(predator, Predator):
                self.island.remove(predator)
                self.island.remove(self)
                self.x, self.y = location
                self.island.register(self)
                self.starve_clock = self.starve_time
                self.moved = True
        self.hunt_clock = self.hunt_time

    def clock_tick(self) -> None:
        """advance all clocks and remove a human that has starved"""
        super().clock_tick()
        self.hunt_clock -= 1
        self.starve_clock -= 1
        if self.starve_clock <= 0:
            self.island.remove(self)


def main(predator_breed_time: int = 6, predator_starve_time: int = 3,
         initial_predators: int = 10, prey_breed_time: int = 3,
         initial_prey: int = 50, size: int = 10, ticks: int = 300,
         human_breed_time: int = 8, human_starve_time: int = 6,
         human_hunt_time: int = 2, initial_humans: int = 3,
         convergence_window: int = 30, seed: int | None = 42,
         show_plot: bool = True) -> None:
    """simulate and plot prey, predator, and human populations

    args:
        predator_breed_time: ticks between predator births
        predator_starve_time: ticks a predator can survive without prey
        initial_predators: starting predator count
        prey_breed_time: ticks between prey births
        initial_prey: starting prey count
        size: side length of the island grid
        ticks: requested tick limit, capped at 1000
        human_breed_time: ticks between human births
        human_starve_time: ticks a human survives without hunting
        human_hunt_time: ticks between human hunting attempts
        initial_humans: starting human count
        convergence_window: consecutive unchanged counts considered stable
        seed: random seed for repeatable experiments, or None
        show_plot: whether to display the matplotlib window

    raises:
        ValueError: if time parameters are not positive
    """
    periods = (predator_breed_time, predator_starve_time, prey_breed_time,
               human_breed_time, human_starve_time, human_hunt_time,
               convergence_window)
    if any(period <= 0 for period in periods) or ticks < 0:
        raise ValueError("Time parameters must be positive; ticks nonnegative")
    if seed is not None:
        random.seed(seed)

    Predator.breed_time = predator_breed_time
    Predator.starve_time = predator_starve_time
    Prey.breed_time = prey_breed_time
    Human.breed_time = human_breed_time
    Human.starve_time = human_starve_time
    Human.hunt_time = human_hunt_time

    isle = Island(size, initial_prey, initial_predators, initial_humans)
    print("INITIAL ISLAND (tick 0)")
    print(isle)

    prey_counts = [isle.count_prey()]
    predator_counts = [isle.count_predators()]
    human_counts = [isle.count_humans()]
    unchanged_ticks = 0
    max_ticks = min(ticks, 1000)

    print("\nTick | Prey | Predators | Humans")
    print(f"{0:4d} | {prey_counts[-1]:4d} | {predator_counts[-1]:9d} | "
          f"{human_counts[-1]:6d}")

    for tick in range(1, max_ticks + 1):
        isle.clear_all_moved_flags()

        #does snapshot to prevent newborns or relocated animals from acting twice.
        for animal in isle.animals():
            if isle.animal(animal.x, animal.y) is not animal:
                continue
            if isinstance(animal, Predator):
                animal.eat()
            elif isinstance(animal, Human):
                animal.hunt()
            animal.move()
            animal.breed()
            animal.clock_tick()

        prey_counts.append(isle.count_prey())
        predator_counts.append(isle.count_predators())
        human_counts.append(isle.count_humans())
        current = (prey_counts[-1], predator_counts[-1], human_counts[-1])
        previous = (prey_counts[-2], predator_counts[-2], human_counts[-2])
        unchanged_ticks = unchanged_ticks + 1 if current == previous else 0

        if tick % 10 == 0 or tick == 1 or unchanged_ticks >= convergence_window:
            print(f"{tick:4d} | {current[0]:4d} | {current[1]:9d} | "
                  f"{current[2]:6d}")
        if unchanged_ticks >= convergence_window:
            print(f"Populations unchanged for {convergence_window} ticks.")
            break

    print(f"\nFINAL ISLAND (tick {tick if max_ticks else 0})")
    print(isle)
    print(f"Final populations: Prey={prey_counts[-1]}, "
          f"Predators={predator_counts[-1]}, Humans={human_counts[-1]}")

    time_axis = range(len(prey_counts))
    plt.figure(figsize=(10, 5.5))
    plt.plot(predator_counts, color="blue", label="Predators")
    plt.plot(prey_counts, color="green", label="Prey")
    plt.plot(human_counts, color="red", label="Humans")
    plt.xlabel("Time")
    plt.ylabel("Population")
    plt.title("Prey, Predator, and Human Populations")
    plt.legend(loc="center right")
    plt.xlim(0, len(prey_counts) - 1)
    plt.ylim(bottom=0)
    plt.savefig("population_chart.png")
    plt.show()

    if show_plot:
        plt.show()
    plt.close()


if __name__ == "__main__":
    main()