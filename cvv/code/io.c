#include <stdio.h>

int main()
{
    int age;
    char name[20];

    printf("Enter your age: ");
    scanf("%d", &age);          // & = address of age
    printf("Enter your name: ");
    scanf("%s", name);          // no & : array name is an address
    printf("Hi %s, next year you will be %d\n", name, age + 1);
    return 0;
}
