#include <stdio.h>

int total = 0;              // global: whole file, lives whole program

void visit()
{
    int a = 0;              // auto: created fresh on every call
    static int s = 0;       // static: created once, keeps its value
    a++; s++; total++;
    printf("auto = %d, static = %d\n", a, s);
}

int main()
{
    visit(); visit(); visit();
    printf("total = %d\n", total);
    return 0;
}
