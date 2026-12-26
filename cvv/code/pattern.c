#include <stdio.h>

int main()
{
    int rows = 4;
    for (int i = 1; i <= rows; i++) {         // outer loop: rows
        for (int j = 1; j <= i; j++)          // inner loop: stars in row i
            printf("* ");
        printf("\n");
    }
    return 0;
}
