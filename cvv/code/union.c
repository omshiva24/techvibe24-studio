#include <stdio.h>

struct S { int i; float f; char c; };
union  U { int i; float f; char c; };

int main()
{
    printf("struct = %zu bytes, union = %zu bytes\n", sizeof(struct S), sizeof(union U));

    union U u;
    u.i = 65;
    printf("u.i = %d, u.c = %c\n", u.i, u.c);   // same memory, read as char
    u.f = 2.5;                                  // overwrites i
    printf("u.f = %.1f\n", u.f);
    return 0;
}
