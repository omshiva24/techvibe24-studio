#include <stdio.h>

int main()
{
    printf("%d\n", printf("Hi"));           // inner printf returns 2
    printf("%zu\n", sizeof('A'));           // in C, 'A' is an int
    printf("%d\n", 5 / 2 * 2);              // 2 * 2
    printf("%.1f\n", 5 / 2 * 2.0);          // 2 * 2.0
    float f = 0.1;
    printf("%s\n", f == 0.1 ? "equal" : "not equal");
    unsigned char c = 255;
    c = c + 1;
    printf("%d\n", c);                      // wraps around to 0
    int i;
    for (i = 0; i < 3; i++);                // semicolon: empty loop
    printf("i = %d\n", i);
    return 0;
}
