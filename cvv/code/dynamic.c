#include <stdio.h>
#include <stdlib.h>

int main()
{
    int n = 3;
    int *a = (int *)malloc(n * sizeof(int));    // garbage values
    int *b = (int *)calloc(n, sizeof(int));     // all zeros
    if (a == NULL || b == NULL) return 1;       // always check!

    for (int i = 0; i < n; i++) a[i] = (i + 1) * 10;
    a = (int *)realloc(a, 5 * sizeof(int));     // grow to 5
    a[3] = 40; a[4] = 50;

    for (int i = 0; i < 5; i++) printf("%d ", a[i]);
    printf("\ncalloc: %d %d %d\n", b[0], b[1], b[2]);
    free(a);                                    // give memory back
    free(b);
    return 0;
}
