import sys

def building_view(buildings):
    curr_tallest = -1
    count = 0
    
    if len(buildings) == 1:
        return 1
    
    for height in reversed(buildings):
        
        if height > curr_tallest:
            count += 1
            curr_tallest = height
            
    return count


def main():
    lines = [line.strip() for line in sys.stdin if line.strip()]
    for line in lines:
        buildings = list(map(int, line.split()))
        
        print(f'{building_view(buildings)}')
    
if __name__ == "__main__":
    main()