#include <stdio.h>

struct Student {
    int roll;
    char name[20];
    float cgpa;
};

int main()
{
    struct Student s1 = {1, "Ravi", 8.5};
    struct Student *p = &s1;

    printf("%d %s %.1f\n", s1.roll, s1.name, s1.cgpa);   // dot with a variable
    p->cgpa = 9.0;                                       // arrow with a pointer
    printf("%s now has %.1f\n", p->name, s1.cgpa);
    printf("sizeof(struct Student) = %zu\n", sizeof(struct Student));
    return 0;
}
