#include <stdio.h>

int main()
{
    int n = 153, temp = n, sum = 0;

    while (temp > 0) {
        int d = temp % 10;
        sum = sum + d * d * d;      // 3-digit number: cube of each digit
        temp = temp / 10;
    }
    printf("%d is %san Armstrong number\n", n, sum == n ? "" : "not ");
    return 0;
}
