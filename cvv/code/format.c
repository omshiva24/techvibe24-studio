#include <stdio.h>

int main()
{
    int age = 21;
    float cgpa = 9.02;
    char grade = 'A';
    char name[] = "Ravi";

    printf("%d\n", age);        // integer
    printf("%f\n", cgpa);       // float: 6 decimals by default
    printf("%.2f\n", cgpa);     // float: 2 decimals
    printf("%c\n", grade);      // one character
    printf("%s\n", name);       // string
    printf("%x %o\n", 255, 8);  // hexadecimal, octal
    printf("%5d|\n", 42);       // width 5, right aligned
    return 0;
}
