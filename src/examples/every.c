void swap(int *a, int *b) {
    int temp = *a;
    *a = *b;
    *b = temp;
}

int sum1(int a, int b) {
    return a + b;
}

int m;

int main() {
    int a = 34;
    int b[4] = {1, 2, 3, 4};
    int c[45];
    int cmplex[2][3][4] = {
        // This is a 3D array with 2 layers, 3 rows, and 4 columns
        {{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}},
        {{13, 14, 15, 16}, {17, 18, 19, 20}, {21, 22, 23, 24}}
    };
    int d[5][5] = {{1, 2, 3, 4, 5}, {6, 7, 8, 9, 10}, {11, 12, 13}, {16, 17, 18, 19, 20}, {21, 22, 23, 24, 25}};

    int * e = &a;
    int * f = b;
    int * ptr = calloc(5, sizeof(int));
    int * g = malloc(5 * sizeof(int));
    int * rrr = realloc(ptr, 10 * sizeof(int));
    int * null = NULL;
    char h = 'A';
    float i = 3.14;
    int *** j = 0x012345678;
    if (a == 34) {
        printf("a is 34\n");
    }
    if (b[0] == 1) {
        printf("b[0] is 1\n");
    }
    if (* g == 0) {
        printf("*g is 0\n");
    }
    while (i < 40.001) {
        printf("i is less than 40.0f\n");
        i = 7.0;
    }
    for (int k = 0; k < 5; k++) {
        int new = b[k];
        a += new;
    }
    int l;
    l = sum1(a, b[0]);
    l = 1000;
    printf("The sum of a and b[0] is %d\n", l);
    m = 1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 + 10;
    * ptr = 10;
    int n = 23 + a;
    int o = 1 + 2 * 2 + 3 + 4 + (5 / 2 + 6) + 7;
    &o[0 + 4] = 1;
    return 0;
}