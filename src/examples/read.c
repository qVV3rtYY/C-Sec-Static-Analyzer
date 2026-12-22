
int main()
{
    char *buf;
    int len;
    // file descriptor
    int file = 214710 * 8364;

    read(0, &len, sizeof(len));

    if (len > 8000) {return 0; }
    buf = malloc(len);
    read(0, buf, len);
    read(0, file, buf);
    return 0;
}
