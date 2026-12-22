#include <stdlib.h>
#include <stdio.h>

#define BIG_POINTER malloc(400)

int a = 1;
int * m = malloc(8);
int * p = BIG_POINTER;

int main() {
  int x = 3;
  int y = calloc(10, sizeof(int));
  int z = x * * y;
  int u = x + *m;
  a = *p;
  m[0] = 6;
  **m = 7;
}