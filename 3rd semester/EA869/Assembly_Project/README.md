# Assignment – Combinations with a Recursive Subroutine

This AVR assembly program calculates combinations `C(N,K)` using a recursive subroutine. The program passes `N` and `K` on the stack, applies the base cases and returns the result on the stack. The source code is in `Projeto10.asm`, a file with the `.asm` extension.

## How to open and run the program in AVR-SIM

1. Download or clone this repository. If you downloaded the ZIP file, extract it.
2. Open AVR-SIM.
3. From the **Project** menu, choose **Open** and select `Projeto10.asm`.
4. Click **Assemble** to assemble the program.
5. Click **Simulate** and then **Run/Go** to run the program until it reaches the `fim` loop.
6. Check the result in `r16`. The stack pointer should return to `0x08FF` after the main program pops the result.

The active case uses `N=10` and `K=3`. The expected result is `120` (`0x78`). To run another case, go to the `principal` block of the `.asm` file, comment out the two lines for the active case and uncomment the two lines for the desired case. Leave only one `N,K` pair active at a time.

## Recurrence rule

```text
f(N,K) = N                         if K = 1
f(N,K) = 1                         if K = N
f(N,K) = f(N-1,K) + f(N-1,K-1)    if 1 < K < N
```

## Flowchart

The file `fluxograma.mmd` contains the Mermaid source code. For GitHub to display the diagram in the README, the code must also appear in a `mermaid` block, as shown below.

```mermaid
flowchart TD
    A([Start]) --> B[Initialize the stack]
    B --> C[Push N and K]
    C --> D[Call combina]
    D --> E{Does K equal 1?}
    E -- Yes --> F[Set result to N]
    E -- No --> G{Does K equal N?}
    G -- Yes --> H[Set result to 1]
    G -- No --> I[Prepare N minus 1 and K]
    I --> J[Call combina recursively]
    J --> K[Prepare N minus 1 and K minus 1]
    K --> L[Call combina recursively]
    L --> M[Add the two results]
    F --> N[Push the result and return]
    H --> N
    M --> N
    N --> O[Main program retrieves the result]
    O --> P([End])
```
