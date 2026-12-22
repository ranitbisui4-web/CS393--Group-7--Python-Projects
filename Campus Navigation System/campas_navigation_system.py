import heapq
from collections import deque





SAMPLE_ROADS = [
    ("Main Gate", "CSE", 120, 2, True),
    ("Main Gate", "Library", 180, 3, True),
    ("CSE", "Library", 70, 1, False),
    ("CSE", "Canteen", 100, 2, True),
    ("Library", "Auditorium", 80, 2, True),
    ("Canteen", "Auditorium", 50, 1, True)
]

campus = {}


blocked = set()




def add_road(a, b, distance, time, accessible):

    # Create locations automatically
    if a not in campus:
        campus[a] = {}

    if b not in campus:
        campus[b] = {}

    # Add two-way road
    campus[a][b] = (distance, time, accessible)
    campus[b][a] = (distance, time, accessible)


def can_use(a, b, wheelchair):

    accessible = campus[a][b][2]

    road = frozenset((a, b))

    # Check blocked road
    if road in blocked:
        return False

    # Check wheelchair accessibility
    if wheelchair and not accessible:
        return False

    return True




def dijkstra(start, end, wheelchair):

    
    queue = [(0, [start])]

    visited = set()

    while queue:

        distance, path = heapq.heappop(queue)

        current = path[-1]

       
        if current == end:
            return path

        if current in visited:
            continue

        visited.add(current)

      
        for place, road in campus[current].items():

            if place not in visited:

                if can_use(current, place, wheelchair):

                    new_distance = distance + road[0]

                    new_path = path + [place]

                    heapq.heappush(
                        queue,
                        (new_distance, new_path)
                    )

    return None



def bfs(start, end, wheelchair):

    queue = deque()

    queue.append([start])

    visited = {start}

    while queue:

        path = queue.popleft()

        current = path[-1]

        if current == end:
            return path

        for place in campus[current]:

            if place not in visited:

                if can_use(current, place, wheelchair):

                    visited.add(place)

                    new_path = path + [place]

                    queue.append(new_path)

    return None



def make_route(start, end, stops, wheelchair, finder):

    points = [start] + stops + [end]

    route = [start]

    for i in range(len(points) - 1):

        a = points[i]
        b = points[i + 1]

        part = finder(a, b, wheelchair)

        if part is None:
            return None

       
        route += part[1:]

    return route




def calculate_details(path):

    total_distance = 0
    total_time = 0

    for i in range(len(path) - 1):

        a = path[i]
        b = path[i + 1]

        road = campus[a][b]

        total_distance += road[0]
        total_time += road[1]

    return total_distance, total_time




def backup_route(route, start, end, stops, wheelchair):

    options = []

    for a, b in zip(route, route[1:]):

        road = frozenset((a, b))

        blocked.add(road)

        other = make_route(
            start, end, stops, wheelchair, dijkstra
        )

        blocked.remove(road)

        if other is not None and other != route:
            options.append(other)

    if not options:
        return None

    
    best = min(
        options,
        key=lambda p: calculate_details(p)[0]
    )

    return best




def print_route(title, path):

    distance, time = calculate_details(path)

    print("\n", title)

    print("Route:", " -> ".join(path))

    print("Total Distance:", distance, "meters")

    print("Estimated Time:", time, "minutes")

    print(
        "Intermediate Locations:",
        max(len(path) - 2, 0)
    )




def show_result(query, heading):

    start, end, stops, wheelchair = query

    print("\n================================")
    print(heading)
    print("================================")

   
    shortest = make_route(
        start, end, stops, wheelchair, dijkstra
    )

    if shortest is None:

        print("No valid route exists!")

        return

    print_route("SHORTEST ROUTE", shortest)

    
    fewest = make_route(
        start, end, stops, wheelchair, bfs
    )

    if fewest is None:

        print("No alternative route exists!")

        return

    if fewest != shortest:

        print_route(
            "ALTERNATIVE ROUTE (FEWEST LOCATIONS)",
            fewest
        )

    else:

        
        other = backup_route(
            shortest, start, end, stops, wheelchair
        )

        if other is not None:

            print_route(
                "NEXT BEST ALTERNATIVE ROUTE",
                other
            )

        else:

            print("No alternative route exists.")





def show_campus():

    print("\n" + "=" * 85)
    print("                         AVAILABLE ROADS")
    print("=" * 85)

    
    print(
        f"{'From':<14}"
        f"{'To':<14}"
        f"{'Distance':<12}"
        f"{'Time':<10}"
        f"{'Wheelchair':<15}"
        f"{'Status':<10}"
    )

    print("-" * 85)

    shown = set()

    
    for a in campus:

        for b, road in campus[a].items():

            road_name = frozenset((a, b))

            if road_name in shown:
                continue

            shown.add(road_name)

            distance = road[0]
            time = road[1]
            accessible = road[2]

            if accessible:
                wheelchair = "Yes"
            else:
                wheelchair = "No"

            if road_name in blocked:
                status = "BLOCKED"
            else:
                status = "OPEN"

            
            print(
                f"{a:<14}"
                f"{b:<14}"
                f"{str(distance) + ' m':<12}"
                f"{str(time) + ' min':<10}"
                f"{wheelchair:<15}"
                f"{status:<10}"
            )

    print("=" * 85)




def find_place(name):

    name = " ".join(name.split()).lower()

    for place in campus:

        if place.lower() == name:
            return place

    return None



def ask_place(prompt):

    while True:

        name = input(prompt)

        place = find_place(name)

        if place is not None:
            return place

        print("Invalid location!")

        print("Available:", ", ".join(campus))


def ask_stops():

    while True:

        text = input(
            "\nMandatory locations (comma separated, Enter for none): "
        )

        if text.strip() == "":
            return []

        stops = []

        valid = True

        for name in text.split(","):

            place = find_place(name)

            if place is None:

                valid = False
                break

            if place in stops:

                print("Duplicate location:", place)

                valid = False
                break

            stops.append(place)

        if valid:
            return stops

        print("Invalid intermediate location. Try again.")


def ask_yes_no(prompt):

    while True:

        answer = input(prompt + " (y/n): ")

        answer = answer.strip().lower()

        if answer in ("y", "yes"):
            return True

        if answer in ("n", "no"):
            return False

        print("Please enter y or n.")


def ask_number(prompt):

    while True:

        number = input(prompt)

        if number.isdecimal() and int(number) > 0:
            return int(number)

        print("Enter a positive whole number.")



def new_road():

    print("\n========== ADD NEW ROAD ==========")

    a = input("From location: ").strip()

    b = input("To location: ").strip()

    if not a or not b:

        print("Location cannot be empty!")

        return

    a = find_place(a) or a
    b = find_place(b) or b

    if a.lower() == b.lower():

        print("Both locations must be different!")

        return

    if a in campus and b in campus and b in campus[a]:

        print("This road already exists!")

        return

    distance = ask_number("Enter distance (meters): ")

    time = ask_number("Enter time (minutes): ")

    accessible = ask_yes_no(
        "Is this road wheelchair accessible?"
    )

    add_road(a, b, distance, time, accessible)

    print("New road added successfully!")



def main():

    
    for road in SAMPLE_ROADS:

        add_road(*road)

    last_query = None

    print("\n====================================")

    print("   CAMPUS NAVIGATION SYSTEM")

    print("====================================")

    while True:

        print("\n========== MAIN MENU ==========")

        print("1. Show Campus")

        print("2. Add New Road")

        print("3. Find Route")

        print("4. Block Road")

        print("5. Unblock Road")

        print("6. Exit")

        choice = input("\nEnter your choice: ").strip()

       
        if choice == "1":

            show_campus()

        
        elif choice == "2":

            new_road()

       
        elif choice == "3":

            print("\n========== FIND ROUTE ==========")

            start = ask_place("Starting location: ")

            end = ask_place("Destination: ")

            if start == end:

                print("Start and destination cannot be same!")

                continue

            stops = ask_stops()

            
            if start in stops or end in stops:

                print("Start or destination cannot be a mandatory stop!")

                continue

            wheelchair = ask_yes_no(
                "Wheelchair accessible route only?"
            )

            last_query = (
                start,
                end,
                stops,
                wheelchair
            )

            show_result(last_query, "ROUTE RESULT")

        
        elif choice == "4" or choice == "5":

            print("\n========== ROAD MANAGEMENT ==========")

            a = ask_place("First location: ")

            b = ask_place("Second location: ")

            if b not in campus[a]:

                print("No road exists between these locations!")

                continue

            road = frozenset((a, b))

            if choice == "4":

                if road in blocked:

                    print("This road is already blocked!")

                else:

                    blocked.add(road)

                    print("Road blocked successfully!")

            else:

                if road not in blocked:

                    print("This road is already open!")

                else:

                    blocked.remove(road)

                    print("Road unblocked successfully!")

            
            if last_query is not None:

                show_result(
                    last_query,
                    "UPDATED ROUTE AFTER ROAD CHANGE"
                )

        
        elif choice == "6":

            print("\nThank you for using Campus Navigation System!")

            break

        else:

            print("Invalid choice! Please enter 1 to 6.")




if __name__ == "__main__":

    main()
