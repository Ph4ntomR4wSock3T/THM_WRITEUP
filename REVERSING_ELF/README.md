# TRYHACKME : REVERSING ELF
Room for beginner Reverse Engineering CTF players


**POUR CETTE ROOM ON UTILISE GHIDRA POUR DEASSEMBLER ET DECOMPILER EN PSEUDO-C**


[Ghidra - Github ](https://github.com/NationalSecurityAgency/ghidra/releases/tag/Ghidra_12.2_build)

```bash

unzip ghidra_12.2_PUBLIC.zip

cd ghidra_12.2_PUBLIC

./ghidraRun

```

## crackme 1 :
```text

 ./crackme1

[+] **Flag:** `[REDACTED]`

```


## crackme 2 :
```text


strings crackme2

/lib/ld-linux.so.2

libc.so.6

_IO_stdin_used

puts

printf

memset

strcmp

__libc_start_main

/usr/local/lib:$ORIGIN

__gmon_start__

GLIBC_2.0

PTRh

j3jA

[^_]

UWVS

t$,U

[^_]

Usage: %s password

`[REDACTED]`


./crackme2 `[REDACTED]`

Access granted.

[+] **Flag:** `[REDACTED]`


```


## crackme3
```text


 strings crackme3

/lib/ld-linux.so.2

__gmon_start__

libc.so.6

_IO_stdin_used

puts

strlen

malloc

stderr

fwrite

fprintf

strcmp

__libc_start_main

GLIBC_2.0

PTRh

iD$$

D$,;D$

UWVS

[^_]

Usage: %s PASSWORD

malloc failed

ZjByX3kwdXJfNWVjMG5kX2xlNTVvbl91bmJhc2U2NF80bGxfN2gzXzdoMW5nNQ==

Correct password!

Come on, even my aunt Mildred got this one!

ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/

;*2$"8

GCC: (Ubuntu/Linaro 4.6.3-1ubuntu5) 4.6.3

.shstrtab


 echo "[REDACTED]" | base64 -d


[+] **Flag:** `[REDACTED]`


```


## crackme4
```text

undefined8 main(int param_1,undefined8 *param_2)


{

  if (param_1 == 2) {

    compare_pwd(param_2[1]);

  }

  else {

    printf("Usage : %s password\nThis time the string is hidden and we used strcmp\n",

           (char *)*param_2);

  }

  return 0;

}


void compare_pwd(char *param_1)


{

  int iVar1;

  long in_FS_OFFSET;

  char local_28 [24];

  long local_10;

  local_10 = *(long *)(in_FS_OFFSET + 0x28);

  builtin_strncpy(local_28,"I]{I\x14V\x17{WAGQV\x17{TS@",0x13);

  get_pwd(local_28);

  iVar1 = strcmp(local_28,param_1);

  if (iVar1 == 0) {

    puts("password OK");

  }

  else {

    printf("password \\"%s\\" not OK\n",param_1);

  }

  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {

                    /* WARNING: Subroutine does not return */

    __stack_chk_fail();

  }

  return;

}


void get_pwd(long param_1)


{

  int local_c;

  local_c = -1;

  while (local_c = local_c + 1, *(char *)(param_1 + local_c) != '\0') {

    *(byte *)(local_c + param_1) = *(byte *)(param_1 + local_c) ^ 0x24;

  }

  return;

}


\# la fonction get_pwd parcours cette chaine en faisant un et logigue avec cette cle 0x24


print("".join(chr(i^0x24) for i in b"I]{I\x14V\x17{WAGQV\x17{TS@"))


[+] **Flag:** `[REDACTED]`


```


## crackme 5
```text


  local_10 = *(long *)(in_FS_OFFSET + 0x28);

  local_38 = 0x4f;

  local_37 = 0x66;

  local_36 = 100;

  local_35 = 0x6c;

  local_34 = 0x44;

  local_33 = 0x53;

  local_32 = 0x41;

  local_31 = 0x7c;

  local_30 = 0x33;

  local_2f = 0x74;

  local_2e = 0x58;

  local_2d = 0x62;

  local_2c = 0x33;

  local_2b = 0x32;

  local_2a = 0x7e;

  local_29 = 0x58;

  local_28 = 0x33;

  local_27 = 0x74;

  local_26 = 0x58;

  local_25 = 0x40;

  local_24 = 0x73;

  local_23 = 0x58;

  local_22 = 0x60;

  local_21 = 0x34;

  local_20 = 0x74;

  local_1f = 0x58;

  local_1e = 0x74;

  local_1d = 0x7a;

  puts("Enter your input:");

  __isoc99_scanf(&DAT_00400966,local_58);

  iVar1 = strcmp_(local_58,&local_38);

  if (iVar1 == 0) {

    puts("Good game");

  }

  else {

    puts("Always dig deeper");

  }

  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {

                    /* WARNING: Subroutine does not return */

    __stack_chk_fail();

  }

  return 0;

}


valeurs = [

    0x4f, 0x66, 100, 0x6c, 0x44, 0x53, 0x41, 0x7c,

    0x33, 0x74, 0x58, 0x62, 0x33, 0x32, 0x7e, 0x58,

    0x33, 0x74, 0x58, 0x40, 0x73, 0x58, 0x60, 0x34,

    0x74, 0x58, 0x74, 0x7a

]


resultat=  ''.join(chr(valeur) for valeur in valeurs)

print(resultat)


[+] **Flag:** `[REDACTED]`


```


## crackme6
```text


undefined8 main(int param_1,undefined8 *param_2)


{

  if (param_1 == 2) {

    compare_pwd(param_2[1]);

  }

  else {

    printf("Usage : %s password\nGood luck, read the source\n",(char *)*param_2);

  }

  return 0;

}


void compare_pwd(char *param_1)


{

  int iVar1;

  iVar1 = my_secure_test(param_1);

  if (iVar1 == 0) {

    puts("password OK");

  }

  else {

    printf("password \\"%s\\" not OK\n",param_1);

  }

  return;

}


undefined8 my_secure_test(char *param_1)


{

  undefined8 uVar1;

  if ((*param_1 == '\0') || (*param_1 != '1')) {

    uVar1 = 0xffffffff;

  }

  else if ((param_1[1] == '\0') || (param_1[1] != '3')) {

    uVar1 = 0xffffffff;

  }

  else if ((param_1[2] == '\0') || (param_1[2] != '3')) {

    uVar1 = 0xffffffff;

  }

  else if ((param_1[3] == '\0') || (param_1[3] != '7')) {

    uVar1 = 0xffffffff;

  }

  else if ((param_1[4] == '\0') || (param_1[4] != '_')) {

    uVar1 = 0xffffffff;

  }

  else if ((param_1[5] == '\0') || (param_1[5] != 'p')) {

    uVar1 = 0xffffffff;

  }

  else if ((param_1[6] == '\0') || (param_1[6] != 'w')) {

    uVar1 = 0xffffffff;

  }

  else if ((param_1[7] == '\0') || (param_1[7] != 'd')) {

    uVar1 = 0xffffffff;

  }

  else if (param_1[8] == '\0') {

    uVar1 = 0;

  }

  else {

    uVar1 = 0xffffffff;

  }

  return uVar1;

}


\#chaque condition verifie si la valeur est la fin du chaine '\0'jusqu'a 7 ,pour echaper a cette  deuxieme condition qui verifie<br>

si c'est different d'un caractere donne donc pour echaper a cette condition on doit fournir cette caractere .


[+] ./crackme6  `[REDACTED]`

password OK


```


## crackme 7 :
```text


undefined4 main(undefined1 param_1)


{

  int iVar1;

  char *pcVar2;

  byte bVar3;

  char local_80 [100];

  int local_1c;

  int local_18;

  int local_14;

  undefined1 *local_10;

  bVar3 = 0;

  local_10 = &param_1;

  while( true ) {

    while( true ) {

      puts("Menu:\n\n[1] Say hello\n[2] Add numbers\n[3] Quit");

      printf("\n[>] ");

      iVar1 = __isoc99_scanf(&DAT_08048814,&local_14);

      if (iVar1 != 1) {

        puts("Unknown input!");

        return 1;

      }

      if (local_14 != 1) break;

      printf("What is your name? ");

      pcVar2 = local_80;

      for (iVar1 = 0x19; iVar1 != 0; iVar1 = iVar1 + -1) {

        pcVar2[0] = '\0';

        pcVar2[1] = '\0';

        pcVar2[2] = '\0';

        pcVar2[3] = '\0';

        pcVar2 = pcVar2 + ((uint)bVar3 * -2 + 1) * 4;

      }

      iVar1 = __isoc99_scanf(&DAT_0804883a,local_80);

      if (iVar1 != 1) {

        puts("Unable to read name!");

        return 1;

      }

      printf("Hello, %s!\n",local_80);

    }

    if (local_14 != 2) {

      if (local_14 == 3) {

        puts("Goodbye!");

      }

      else if (local_14 == 0x7a69) {

        puts("Wow such h4x0r!");

        giveFlag();

      }

      else {

        printf("Unknown choice: %d\n",local_14);

      }

      return 0;

    }

    printf("Enter first number: ");

    iVar1 = __isoc99_scanf(&DAT_08048875,&local_18);

    if (iVar1 != 1) break;

    printf("Enter second number: ");

    iVar1 = __isoc99_scanf(&DAT_08048875,&local_1c);

    if (iVar1 != 1) {

      puts("Unable to read number!");

      return 1;

    }

    printf("%d + %d = %d\n",local_18,local_1c,local_18 + local_1c);

  }

  puts("Unable to read number!");

  return 1;

}


[*] cette condition else if (local_14 == 0x7a69)

[*] 0x7a69 =  `[REDACTED]` une option cache qui est verifier dans le si


 ./crackme7

Menu:


[1] Say hello

[2] Add numbers

[3] Quit


[>]  `[REDACTED]`

Wow such h4x0r!

[+] **Flag:** `[REDACTED]`


```


## crackme 8
```text

undefined4 main(int param_1,undefined4 *param_2)


{

  undefined4 uVar1;

  int iVar2;

  if (param_1 == 2) {

    iVar2 = atoi((char *)param_2[1]);

    if (iVar2 == -0x35010ff3) {

      puts("Access granted.");

      giveFlag();

      uVar1 = 0;

    }

    else {

      puts("Access denied.");

      uVar1 = 1;

    }

  }

  else {

    printf("Usage: %s password\n",(char *)*param_2);

    uVar1 = 1;

  }

  return uVar1;

}


print(-0x350110ff3)


 ./crackme8 `[REDACTED]`

Access granted.

[+] **Flag:** `[REDACTED]`

```
