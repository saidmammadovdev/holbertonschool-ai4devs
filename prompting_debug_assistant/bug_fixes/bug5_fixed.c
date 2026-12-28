#include <stdio.h>

/* Return the largest value in an array of len integers. */
int max_value(const int *values, int len)
{
    int i;
    int max = values[0];

    for (i = 1; i < len; i++)
    {
        if (values[i] > max)
            max = values[i];
    }
    return (max);
}

int main(void)
{
    int values[] = {-8, -3, -11, -5};

    printf("%d\n", max_value(values, 4));
    return (0);
}
