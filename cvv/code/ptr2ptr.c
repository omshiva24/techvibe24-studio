#include <stdio.h>

int main()
{
    int x = 7;
    int *p = &x;
    int **pp = &p;              // pointer to a pointer

    printf("x = %d, *p = %d, **pp = %d\n", x, *p, **pp);

    int *n = NULL;              // points nowhere (safe default)
    if (n == NULL)
        printf("n is NULL, do not use *n\n");
    return 0;
}
