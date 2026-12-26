#include <stdio.h>

int main()
{
    int a = 12, b = 4;
    char op = '*';

    switch (op) {
        case '+': printf("%d\n", a + b); break;
        case '-': printf("%d\n", a - b); break;
        case '*': printf("%d\n", a * b); break;
        case '/': printf("%d\n", a / b); break;
        default:  printf("Invalid operator\n");
    }
    return 0;
}
