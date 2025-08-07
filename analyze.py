#!/usr/bin/env python3
"""
eBPF Bytecode Analysis Tool
Analyzes the compiled eBPF program and explains the instructions
"""

import subprocess
import sys

def analyze_ebpf_bytecode():
    print("🔍 eBPF Bytecode Analysis")
    print("=" * 50)
    
    try:
        # Get the disassembly
        result = subprocess.run([
            "/opt/homebrew/opt/llvm/bin/llvm-objdump", 
            "-d", 
            "simple_ebpf.o"
        ], capture_output=True, text=True, check=True)
        
        lines = result.stdout.split('\n')
        
        # Find the function section
        in_function = False
        for line in lines:
            if "xdp_packet_counter" in line:
                in_function = True
                print(f"📍 {line}")
                continue
                
            if in_function and line.strip():
                if line.startswith("       "):
                    parts = line.strip().split('\t')
                    if len(parts) >= 3:
                        offset = parts[0].rstrip(':')
                        bytecode = parts[1]
                        instruction = parts[2]
                        
                        explanation = explain_instruction(instruction)
                        print(f"  {offset}: {instruction:<30} // {explanation}")
                elif line.strip() and not line.startswith(" "):
                    break
                    
    except subprocess.CalledProcessError as e:
        print(f"Error running llvm-objdump: {e}")
        return False
    
    print("\n📚 eBPF Instruction Summary:")
    print("- This program implements a simple packet counter")
    print("- It uses a BPF map to store the counter value")
    print("- Each packet increments the counter by 1")
    print("- Returns XDP_PASS (2) to allow packet forwarding")
    
    return True

def explain_instruction(instruction):
    """Explain what each eBPF instruction does"""
    explanations = {
        "w1 = 0x0": "Load immediate 0 into register w1 (32-bit)",
        "*(u32 *)(r10 - 0x4) = w1": "Store w1 at stack offset -4 (key = 0)",
        "r2 = r10": "Copy stack pointer to r2",
        "r2 += -0x4": "Point r2 to the key on stack",
        "r1 = 0x0 ll": "Load map file descriptor into r1",
        "call 0x1": "Call BPF helper function (map_lookup_elem)",
        "if r0 == 0x0 goto": "Check if map lookup returned NULL",
        "r1 = *(u64 *)(r0 + 0x0)": "Load current counter value",
        "r1 += 0x1": "Increment counter by 1",
        "*(u64 *)(r0 + 0x0) = r1": "Store new counter value back to map",
        "w0 = 0x2": "Set return value to XDP_PASS (2)",
        "exit": "Exit from BPF program"
    }
    
    for pattern, explanation in explanations.items():
        if pattern in instruction:
            return explanation
    
    return "eBPF instruction"

if __name__ == "__main__":
    if not analyze_ebpf_bytecode():
        sys.exit(1)