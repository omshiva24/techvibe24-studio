#include <stdio.h>

int main()
{
    int x = 0, count = 0;

    if (x != 0 && 10 / x > 1)       // right side never runs: no crash
        printf("big\n");

    if (x == 0 || ++count)          // left side is true: ++count skipped
        printf("count = %d\n", count);

    printf("%d %d %d\n", 5 > 3 && 2 > 9, 5 > 3 || 2 > 9, !5);
    return 0;
}
