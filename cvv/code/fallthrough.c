#include <stdio.h>

int main()
{
    int day = 2;
    switch (day) {
        case 1: printf("Monday\n");
        case 2: printf("Tuesday\n");     // no break here...
        case 3: printf("Wednesday\n");   // ...so this runs too
        default: printf("Done\n");
    }
    return 0;
}
