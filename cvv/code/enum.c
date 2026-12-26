#include <stdio.h>

enum Day { MON = 1, TUE, WED, THU, FRI };
typedef unsigned int uint;          // typedef = a new name for a type

int main()
{
    enum Day today = WED;
    uint marks = 95;
    printf("WED = %d, FRI = %d\n", today, FRI);
    printf("marks = %u\n", marks);
    return 0;
}
