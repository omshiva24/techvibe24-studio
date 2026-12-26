#include <stdio.h>

int main()
{
    int marks = 78;

    if (marks >= 90)
        printf("Grade A\n");
    else if (marks >= 75)
        printf("Grade B\n");
    else if (marks >= 50)
        printf("Grade C\n");
    else
        printf("Fail\n");

    printf("%d is %s\n", marks, marks % 2 == 0 ? "even" : "odd");
    return 0;
}
