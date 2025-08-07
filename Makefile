CC = clang
LLC = /opt/homebrew/opt/llvm/bin/llc
CFLAGS = -O2 -target bpf -c

# For macOS, we need to adjust paths and dependencies
INCLUDES = -I/usr/include

all: simple_ebpf.o loader

simple_ebpf.o: simple_ebpf.c
	$(CC) $(CFLAGS) $(INCLUDES) -o simple_ebpf.o simple_ebpf.c

loader: loader.c
	@echo "Note: This loader requires libbpf which may not be available on macOS"
	@echo "This is a reference implementation for educational purposes"
	$(CC) -o loader loader.c -lbpf || echo "libbpf not found - this is expected on macOS"

clean:
	rm -f simple_ebpf.o loader

.PHONY: all clean