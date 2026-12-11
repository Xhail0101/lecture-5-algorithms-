
import heapq

# Campus map represented as a weighted graph.
# Each weight represents distance in meters.

campus_map = {
    "Main Gate": {
        "Library": 120,
        "Administration": 200
    },
    "Library": {
        "Main Gate": 120,
        "Engineering": 150,
        "Cafeteria": 100
    },
    "Administration": {
        "Main Gate": 200,
        "Science": 180
    },
    "Engineering": {
        "Library": 150,
        "Science": 130,
        "Sports Center": 250
    },
    "Cafeteria": {
        "Library": 100,
        "Science": 170,
        "Sports Center": 200
    },
    "Science": {
        "Administration": 180,
        "Engineering": 130,
        "Cafeteria": 170
    },
    "Sports Center": {
        "Engineering": 250,
        "Cafeteria": 200
    }
}


def dijkstra(graph, start, target):
    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}

    distances[start] = 0

    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_node = heapq.heappop(
            priority_queue
        )

        if current_distance > distances[current_node]:
            continue

        if current_node == target:
            break

        for neighbor, weight in graph[current_node].items():
            new_distance = current_distance + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_node

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )

    if distances[target] == float("inf"):
        return None, float("inf")

    # Reconstruct the shortest path
    path = []
    current = target

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    return path, distances[target]


def display_locations():
    print("\n===== CAMPUS LOCATIONS =====")

    for location in campus_map:
        print("-", location)


def main():
    print("================================")
    print("      CAMPUS NAVIGATOR")
    print("   Dijkstra Shortest Path")
    print("================================")

    while True:
        display_locations()

        start = input("\nEnter starting location: ").strip()
        target = input("Enter destination: ").strip()

        if start not in campus_map or target not in campus_map:
            print("\nInvalid location! Please try again.")
            continue

        if start == target:
            print("\nYou are already at your destination!")
            print("Distance: 0 meters")
        else:
            path, distance = dijkstra(
                campus_map, start, target
            )

            if path is None:
                print("\nNo route found!")
            else:
                print("\n===== SHORTEST ROUTE =====")

                for index, location in enumerate(path):
                    print(f"{index + 1}. {location}")

                print("\nTotal Distance:", distance, "meters")

        choice = input(
            "\nFind another route? (y/n): "
        ).strip().lower()

        if choice != "y":
            print("\nThank you for using Campus Navigator!")
            break


if __name__ == "__main__":
    main()
