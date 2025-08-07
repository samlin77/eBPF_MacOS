# eBPF Practice on macOS

This directory contains a simple eBPF program for learning purposes.

## What's Included

1. **simple_ebpf.c** - A basic XDP eBPF program that counts packets
2. **loader.c** - A userspace loader program (Linux-specific)
3. **Makefile** - Build configuration

## Important Notes for macOS

⚠️ **eBPF is primarily a Linux kernel feature**. While we can compile eBPF programs on macOS using LLVM, we cannot actually run them because:

- macOS doesn't have the Linux kernel's eBPF subsystem
- No XDP (eXpress Data Path) support
- No BPF maps or helper functions

## What You Can Do on macOS

### 1. Compile eBPF Programs
```bash
make simple_ebpf.o
```

### 2. Examine Compiled Bytecode
```bash
# View the compiled BPF bytecode
objdump -d simple_ebpf.o

# Or use llvm-objdump for more detailed output
/opt/homebrew/opt/llvm/bin/llvm-objdump -d simple_ebpf.o
```

### 3. Study eBPF Assembly
The compilation process will show you how C code translates to eBPF bytecode instructions.

## Learning Path

1. **Understand the Code Structure**
   - BPF map definition
   - SEC() macros for program and map placement
   - XDP program structure
   - Return codes (XDP_PASS, XDP_DROP, etc.)

2. **Compile and Examine**
   - Compile the program to see eBPF bytecode
   - Study the assembly output
   - Understand instruction format

3. **Next Steps for Real eBPF Development**
   - Use a Linux VM or container
   - Try online eBPF playgrounds
   - Use bpftrace for simple tracing
   - Explore tools like BCC (BPF Compiler Collection)

## Running on Linux

If you move this code to a Linux system, you would:

```bash
# Install dependencies
sudo apt install libbpf-dev clang llvm

# Compile
make

# Load and run (requires root privileges)
sudo ./loader
```

## Educational Value

Even on macOS, this setup helps you:
- Learn eBPF program structure
- Understand compilation process
- Study bytecode generation
- Prepare for Linux eBPF development