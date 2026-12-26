#include <stdio.h>

int main()
{
    printf("7 / 2      = %d\n", 7 / 2);        // int / int = int
    printf("7 %% 2      = %d\n", 7 % 2);        // remainder
    printf("-7 / 2     = %d\n", -7 / 2);       // rounds toward zero
    printf("-7 %% 2     = %d\n", -7 % 2);       // sign follows the left side
    printf("7.0 / 2    = %.1f\n", 7.0 / 2);    // one float makes it float
    printf("(float)7/2 = %.1f\n", (float)7 / 2);
    return 0;
}
