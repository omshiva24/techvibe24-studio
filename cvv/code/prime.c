#include <stdio.h>

int main()
{
    int n = 29, isPrime = 1;

    if (n < 2) isPrime = 0;
    for (int i = 2; i * i <= n; i++) {   // check up to square root
        if (n % i == 0) { isPrime = 0; break; }
    }
    printf("%d is %s\n", n, isPrime ? "prime" : "not prime");
    return 0;
}
