#include <stdio.h>
#include <string.h>

int main()
{
    char s[] = "madam";
    int n = strlen(s), isPal = 1;

    for (int i = 0; i < n / 2; i++) {
        if (s[i] != s[n - 1 - i]) isPal = 0;    // compare from both ends
    }
    for (int i = 0, j = n - 1; i < j; i++, j--) {
        char t = s[i]; s[i] = s[j]; s[j] = t;   // swap to reverse
    }
    printf("Reversed: %s\n", s);
    printf("%s\n", isPal ? "Palindrome" : "Not a palindrome");
    return 0;
}
