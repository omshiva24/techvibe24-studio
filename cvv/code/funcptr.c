#include <stdio.h>

int add(int a, int b) { return a + b; }
int mul(int a, int b) { return a * b; }

int main()
{
    int (*op)(int, int);            // pointer to a function
    op = add;
    printf("add: %d\n", op(3, 4));
    op = mul;
    printf("mul: %d\n", op(3, 4));
    return 0;
}
