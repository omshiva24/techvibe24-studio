#include <stdio.h>

int main()
{
    FILE *fp = fopen("notes.txt", "w");     // w = write (creates file)
    if (fp == NULL) { printf("Cannot open file\n"); return 1; }
    fprintf(fp, "C viva\nFile handling\n");
    fclose(fp);

    char line[50];
    fp = fopen("notes.txt", "r");           // r = read
    while (fgets(line, sizeof(line), fp) != NULL)
        printf("Read: %s", line);
    fclose(fp);
    return 0;
}
