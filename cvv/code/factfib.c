#include <stdio.h>

int main()
{
    int n = 5;
    long fact = 1;
    for (int i = 1; i <= n; i++)
        fact = fact * i;
    printf("%d! = %ld\n", n, fact);

    int a = 0, b = 1;               // Fibonacci: next = sum of last two
    printf("Fibonacci: ");
    for (int i = 0; i < 8; i++) {
        printf("%d ", a);
        int next = a + b;
        a = b;
        b = next;
    }
    printf("\n");
    return 0;
}
