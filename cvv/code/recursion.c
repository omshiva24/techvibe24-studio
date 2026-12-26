#include <stdio.h>

int fact(int n)
{
    if (n == 0) return 1;           // base case: stops the recursion
    return n * fact(n - 1);         // the function calls itself
}

int fib(int n)
{
    if (n <= 1) return n;
    return fib(n - 1) + fib(n - 2);
}

int main()
{
    printf("fact(5) = %d\n", fact(5));
    printf("fib(7)  = %d\n", fib(7));
    return 0;
}
