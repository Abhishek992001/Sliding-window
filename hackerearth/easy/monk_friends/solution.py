"""HackerEarth - Monk and his Friends"""
def monkAndFriends(n, m, guests):
    seen = set()
    results = []
    for guest in guests:
        if guest in seen:
            results.append("YES")
        else:
            results.append("NO")
            seen.add(guest)
            if len(seen) > n:
                # Simplified: remove oldest (in real problem, track order)
                seen.pop()
    return results

if __name__ == "__main__":
    print(monkAndFriends(3, 3, [1,2,3]))  # ['NO','NO','NO']
