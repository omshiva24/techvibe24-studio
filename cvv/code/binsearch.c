#include <stdio.h>

int main()
{
    int a[] = {3, 8, 15, 23, 42, 57, 61}, n = 7, key = 42;
    int low = 0, high = n - 1, pos = -1;

    while (low <= high) {
        int mid = (low + high) / 2;
        if (a[mid] == key) { pos = mid; break; }
        else if (a[mid] < key) low = mid + 1;   // key is on the right
        else high = mid - 1;                    // key is on the left
    }
    printf("%d found at index %d\n", key, pos);
    return 0;
}
