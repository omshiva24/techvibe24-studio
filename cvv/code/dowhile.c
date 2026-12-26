#include <stdio.h>

int main()
{
    int i = 10;

    while (i < 5) {             // checked first: false, body never runs
        printf("while: %d\n", i);
        i++;
    }

    do {                        // body runs first, then checks
        printf("do-while: %d\n", i);
        i++;
    } while (i < 5);
    return 0;
}
