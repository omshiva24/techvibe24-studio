#include <stdio.h>
#define PI 3.14
#define SQUARE(x) x * x             // no brackets: a trap!
#define SQ(x) ((x) * (x))           // the safe way
#define DEBUG

int main()
{
    printf("Area = %.2f\n", PI * 2 * 2);
    printf("SQUARE(2+3) = %d\n", SQUARE(2 + 3));   // 2 + 3 * 2 + 3
    printf("SQ(2+3)     = %d\n", SQ(2 + 3));
#ifdef DEBUG
    printf("Debug mode is on\n");
#endif
    return 0;
}
