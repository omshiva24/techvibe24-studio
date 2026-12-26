#include <stdio.h>

void swapValue(int x, int y)        // gets COPIES
{
    int t = x; x = y; y = t;
}

void swapRef(int *x, int *y)        // gets ADDRESSES
{
    int t = *x; *x = *y; *y = t;
}

int main()
{
    int a = 10, b = 20;
    swapValue(a, b);
    printf("After call by value:     a = %d, b = %d\n", a, b);
    swapRef(&a, &b);
    printf("After call by reference: a = %d, b = %d\n", a, b);
    return 0;
}
