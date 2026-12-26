#include <stdio.h>

int main()
{
    int a = 5, b = 3;               // 5 = 0101, 3 = 0011
    printf("a & b  = %d\n", a & b);   // 0001 = 1
    printf("a | b  = %d\n", a | b);   // 0111 = 7
    printf("a ^ b  = %d\n", a ^ b);   // 0110 = 6
    printf("~a     = %d\n", ~a);      // -(5+1) = -6
    printf("a << 1 = %d\n", a << 1);  // 1010 = 10 (x2)
    printf("a >> 1 = %d\n", a >> 1);  // 0010 = 2  (/2)
    return 0;
}
