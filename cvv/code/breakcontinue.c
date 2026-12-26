#include <stdio.h>

int main()
{
    for (int i = 1; i <= 10; i++) {
        if (i == 3) continue;   // skip 3, go to next round
        if (i == 7) break;      // stop the loop at 7
        printf("%d ", i);
    }
    printf("\n");
    return 0;
}
