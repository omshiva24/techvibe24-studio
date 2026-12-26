#include <stdio.h>

int main()
{
    int a = 10, b = 20;
    int max = (a > b) ? a : b;          // ternary operator
    printf("max = %d\n", max);
    printf("%d\n", 2 + 3 * 4);          // * before +  -> 14
    printf("%d\n", (2 + 3) * 4);        // brackets first -> 20
    printf("%d\n", 10 - 4 - 3);         // left to right -> 3
    printf("%d\n", 'A' + 1);            // char is a small int -> 66
    printf("%c\n", 'A' + 1);            // print it as a char -> B
    return 0;
}
