#include <stdio.h>
#include <string.h>

int main()
{
    char s1[20] = "Hello";
    char s2[] = "World";
    char s3[20];

    printf("strlen(s1) = %zu, sizeof(s1) = %zu\n", strlen(s1), sizeof(s1));
    strcpy(s3, s1);                     // copy s1 into s3
    strcat(s1, s2);                     // join s2 to the end of s1
    printf("s1 = %s, s3 = %s\n", s1, s3);
    printf("strcmp = %d\n", strcmp("apple", "apple"));  // 0 = equal
    printf("strcmp < 0 ? %d\n", strcmp("apple", "mango") < 0);
    return 0;
}
