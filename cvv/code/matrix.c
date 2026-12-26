#include <stdio.h>

int main()
{
    int A[2][2] = {{1, 2}, {3, 4}}, B[2][2] = {{5, 6}, {7, 8}}, C[2][2];

    for (int i = 0; i < 2; i++)
        for (int j = 0; j < 2; j++) {
            C[i][j] = 0;
            for (int k = 0; k < 2; k++)
                C[i][j] += A[i][k] * B[k][j];   // row of A x column of B
        }

    for (int i = 0; i < 2; i++)
        printf("%d %d\n", C[i][0], C[i][1]);
    return 0;
}
