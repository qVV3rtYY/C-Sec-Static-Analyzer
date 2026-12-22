#include <stdlib.h>

#define BUFFER_SIZE 8
#define SUM(x, y) (x + y)

int main() {
    char buffer[BUFFER_SIZE];
    char *ptr = malloc(sizeof(int));
    *ptr = 2;
    int ten = 10;

    for (int i = 0; i < 9; i++) {
        buffer[i] = SUM(10 * i, *ptr);
    }

    return 0;
}
