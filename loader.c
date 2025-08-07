#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <bpf/bpf.h>
#include <bpf/libbpf.h>

int main() {
    struct bpf_object *obj;
    int prog_fd, map_fd;
    int err;
    
    // Load BPF object
    obj = bpf_object__open("simple_ebpf.o");
    if (libbpf_get_error(obj)) {
        fprintf(stderr, "ERROR: opening BPF object file failed\n");
        return 1;
    }
    
    // Load BPF program
    err = bpf_object__load(obj);
    if (err) {
        fprintf(stderr, "ERROR: loading BPF object file failed\n");
        return 1;
    }
    
    // Get program file descriptor
    prog_fd = bpf_program__fd(bpf_object__find_program_by_name(obj, "xdp_packet_counter"));
    if (prog_fd < 0) {
        fprintf(stderr, "ERROR: finding program failed\n");
        return 1;
    }
    
    // Get map file descriptor
    map_fd = bpf_object__find_map_fd_by_name(obj, "counter_map");
    if (map_fd < 0) {
        fprintf(stderr, "ERROR: finding map failed\n");
        return 1;
    }
    
    printf("BPF program loaded successfully!\n");
    printf("Program FD: %d\n", prog_fd);
    printf("Map FD: %d\n", map_fd);
    
    // Read counter value every second for 10 seconds
    for (int i = 0; i < 10; i++) {
        __u32 key = 0;
        __u64 value = 0;
        
        if (bpf_map_lookup_elem(map_fd, &key, &value) == 0) {
            printf("Counter value: %llu\n", value);
        }
        sleep(1);
    }
    
    bpf_object__close(obj);
    return 0;
}