int main(){
    char* ptr = malloc(16);
    if (1) {
        free(ptr);
    }
    free(ptr);
    return 0;
}