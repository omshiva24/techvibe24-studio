#include <stdio.h>

int main()
{
    int a[5] = {12, 45, 7, 30, 21};
    int n = 5, sum = 0, max = a[0], key = 30, pos = -1;

    for (int i = 0; i < n; i++) {
        sum = sum + a[i];
        if (a[i] > max) max = a[i];
        if (a[i] == key) pos = i;           // linear search
    }
    printf("Sum = %d, Max = %d\n", sum, max);
    printf("%d found at index %d\n", key, pos);
    printf("Size of array = %zu bytes\n", sizeof(a));
    return 0;
}
