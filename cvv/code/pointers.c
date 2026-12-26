#include <stdio.h>

int main()
{
    int x = 10;
    int *p = &x;            // p stores the address of x

    printf("x  = %d\n", x);
    printf("*p = %d\n", *p);        // value at that address
    *p = 25;                        // change x through p
    printf("x  = %d\n", x);

    int a[3] = {10, 20, 30};
    int *q = a;                     // array name = address of a[0]
    printf("%d %d %d\n", *q, *(q + 1), q[2]);
    printf("q+1 is %td bytes after q\n", (char *)(q + 1) - (char *)q);
    printf("sizeof(p) = %zu\n", sizeof(p));
    return 0;
}
