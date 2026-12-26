#include <stdio.h>

int main()
{
    int n = 1234, original = n, rev = 0;

    while (n > 0) {
        int digit = n % 10;         // last digit
        rev = rev * 10 + digit;     // add it to the reversed number
        n = n / 10;                 // remove the last digit
    }
    printf("Reverse = %d\n", rev);
    printf("%d is %sa palindrome\n", original, rev == original ? "" : "not ");
    return 0;
}
