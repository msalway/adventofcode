#include <iostream>
#include <cmath>

#include <stdlib.h>

class Stone {
    public:
        unsigned long value;
        Stone *next;

        Stone(unsigned long v) {
            value = v;
            next = NULL;
        }
};

unsigned long blink(Stone *stone) {
    unsigned long c = 0;
    Stone *next;
    
    do {
        next = stone->next;
        if (stone->value == 0) {
            stone->value = 1;
        } else {
            unsigned long log = floor(log10(stone->value));
            if (log % 2 >= 1) {
                unsigned long mid = pow(10,(floor(log)+1)/2);
                Stone *newstone = new Stone(stone->value % mid);
                newstone->next = stone->next;
                stone->next = newstone;
                stone->value = stone->value / mid;
                c += 1;
            } else {
                stone->value *= 2024;
            }
        }
        c += 1;
        stone = next;
    } while (stone != NULL);
    return c;
}

unsigned long count_stones(unsigned long stone,int blinks,int i = 0) {
    if (i == blinks) return 1;
    i += 1;
    if (stone == 0) return count_stones(1,blinks,i);
    unsigned long log = floor(log10(stone));
    if (log % 2 >= 1) {
        unsigned long mid = pow(10,(floor(log)+1)/2);
        return count_stones(stone % mid,blinks,i) + count_stones(stone / mid,blinks,i);
    } else {
        return count_stones(stone * 2024,blinks,i);
    }
}    

void print_stones(Stone *stone) {
    std::cout << "[";
    while (stone != NULL) {
        std::cout << stone->value;
        stone = stone->next;
        if (stone != NULL) std::cout << ", ";
    }
    std::cout << "]\n";
}

int main(int argc, char *argv[]) {
    int iterations = atoi(argv[1]);
    Stone stone = Stone(atol(argv[2]));
    Stone *next = &stone;

    for(int i = 3; i < argc; i++) {
        next->next = new Stone(atoi(argv[i]));
        next = next->next;
    }
    print_stones(&stone);

/*
    for(int i = 1; i <= iterations;i++) {
        unsigned long c = blink(&stone);
        if (c < 20) {
            Stone *next = &stone;
            std::cout << "[";
            while (next != NULL) {
                std::cout << next->value;
                next = next->next;
                if (next != NULL) std::cout << ", ";
            }
            std::cout << "]\n";
        }
        std::cout << i << ": " << c << "\n";
    }
 */
    unsigned long tc = 0;
    for(next = &stone;next != NULL; next = next->next) {
        unsigned long c = count_stones(next->value,iterations);
        std::cout << next->value << " " << c << "\n";
        tc += c;
    }
    std::cout << tc << "\n";

    return 0;
}
/*
with open('input') as f:
    stones = list(map(int,f.readline().strip().split()))

print(stones)

first = Stone(stones[0])
last = first
for s in stones[1:]:
    last.next = Stone(s)
    last = last.next

print(list(first))

def do_blinks(count=75):
    for n in range(1,count+1):
        c = blink(first)
        print(n,c)

#cProfile.run('do_blinks()')
do_blinks()
*/