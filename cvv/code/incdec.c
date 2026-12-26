#include <stdio.h>

int main()
{
    int a = 5, b, c;
    b = a++;        // post: use 5, then a becomes 6
    printf("a = %d, b = %d\n", a, b);
    c = ++a;        // pre: a becomes 7, then use 7
    printf("a = %d, c = %d\n", a, c);
    return 0;
}
