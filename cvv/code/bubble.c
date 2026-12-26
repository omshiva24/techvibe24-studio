#include <stdio.h>

int main()
{
    int a[] = {5, 1, 4, 2, 8}, n = 5;

    for (int i = 0; i < n - 1; i++)             // n-1 passes
        for (int j = 0; j < n - 1 - i; j++)     // compare neighbours
            if (a[j] > a[j + 1]) {              // wrong order? swap
                int t = a[j];
                a[j] = a[j + 1];
                a[j + 1] = t;
            }

    for (int i = 0; i < n; i++) printf("%d ", a[i]);
    printf("\n");
    return 0;
}
