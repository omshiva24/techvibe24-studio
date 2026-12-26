#include <stdio.h>

struct A { char c; int i; };        // 1 + 3 padding + 4
struct B { char c1; char c2; int i; };

int main()
{
    printf("struct A = %zu, struct B = %zu\n", sizeof(struct A), sizeof(struct B));
    return 0;
}
