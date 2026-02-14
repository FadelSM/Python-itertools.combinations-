from itertools import combinations

def solve():
    # Read input: "HACK 2" -> string = "HACK", k = 2
    data = input().split()
    s = data[0]
    k = int(data[1])
    
    # Sort the string lexicographically first
    # This is essential for the combinations to be emitted in order
    sorted_s = sorted(s)
    
    # Iterate through all sizes from 1 up to k
    for i in range(1, k + 1):
        # Generate combinations of length i
        combos = combinations(sorted_s, i)
        
        # Print each combination
        for c in combos:
            print("".join(c))

if __name__ == "__main__":
    solve()
