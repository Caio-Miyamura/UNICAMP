; ==================================================
; Nome: Caio Tatsuo Miyamura
; RA: 278401
; Data: 04/12/2026
; Microcontrolador: ATmega328P
; Atividade: Tarefa 10 - Programação com subrotina
; ==================================================

.include "m328pdef.inc"     ; Carrega as definições de registradores do ATmega328P
.cseg                       ; Indica que as instruções serão colocadas na memória de programa
.org 0x0000                 ; Define o endereço inicial do programa

principal:
    ldi r31, 0x08           ; Carrega em r31 o byte alto do endereço final da SRAM
    out SPH, r31            ; Inicializa o byte alto do ponteiro da pilha
    ldi r31, 0xFF           ; Carrega em r31 o byte baixo do endereço final da SRAM
    out SPL, r31            ; Inicializa o byte baixo do ponteiro da pilha

; Casos de teste: descomente um unico par por vez
; Teste 1: N=10, K=3 (capturas recebidas; caso ativo)
    ldi r16, 0x0A           ; N = 10 (caso ativo)
    ldi r17, 0x03           ; K = 3 (caso ativo)

; Teste 2: N=2, K=1 (N e K proximos do limite inferior)
; ldi r16, 0x02
; ldi r17, 0x01

; Teste 3: N=2, K=2 (K proximo do limite superior para N pequeno)
; ldi r16, 0x02
; ldi r17, 0x02

; Teste 4: N=10, K=9 (K proximo do limite superior)
; ldi r16, 0x0A
; ldi r17, 0x09

    push r16                ; Passa N para a subrotina pela pilha
    push r17                ; Passa K para a subrotina pela pilha
    call combina            ; Chama a subrotina recursiva

    pop r16                 ; Retira da pilha o resultado calculado
; O resultado fica em r16; para N=10 e K=3, deve ser 120

fim:
    rjmp fim                ; Mantém o programa parado após o cálculo

combina:
    pop r24                 ; Retira temporariamente da pilha o byte baixo do endereço de retorno
    pop r25                 ; Retira temporariamente da pilha o byte alto do endereço de retorno
    pop r17                 ; Recupera K, que foi empilhado por último
    pop r16                 ; Recupera N

    push r25                ; Guarda novamente o byte alto do endereço de retorno
    push r24                ; Guarda novamente o byte baixo do endereço de retorno

    cpi r17, 1              ; Compara K com 1
    breq caso_k_igual_1     ; Se K=1, o resultado é N

    cp r17, r16             ; Compara K com N
    breq caso_k_igual_n     ; Se K=N, o resultado é 1

; Calcula primeiro f(N-1,K)
    push r16                ; Guarda o N original para recuperá-lo após a chamada recursiva
    push r17                ; Guarda o K original para recuperá-lo após a chamada recursiva

    mov r18, r16            ; Copia N para preparar o primeiro parâmetro recursivo
    dec r18                 ; Calcula N-1
    push r18                ; Passa N-1 para a chamada recursiva
    push r17                ; Passa K sem alteração para a chamada recursiva
    call combina            ; Calcula f(N-1,K)

    pop r20                 ; Recupera o resultado de f(N-1,K)
    pop r17                 ; Restaura o K original
    pop r16                 ; Restaura o N original
    push r20                ; Guarda o primeiro resultado enquanto calcula o segundo

; Calcula depois f(N-1,K-1)
    push r16                ; Guarda novamente o N original
    push r17                ; Guarda novamente o K original

    mov r18, r16            ; Copia N para preparar o primeiro parâmetro recursivo
    dec r18                 ; Calcula N-1
    push r18                ; Passa N-1 para a chamada recursiva

    mov r18, r17            ; Copia K para preparar o segundo parâmetro recursivo
    dec r18                 ; Calcula K-1
    push r18                ; Passa K-1 para a chamada recursiva
    call combina            ; Calcula f(N-1,K-1)

    pop r21                 ; Recupera o resultado de f(N-1,K-1)
    pop r17                 ; Restaura o K original
    pop r16                 ; Restaura o N original
    pop r20                 ; Recupera o resultado guardado de f(N-1,K)

    add r20, r21            ; Soma f(N-1,K) + f(N-1,K-1)
    mov r18, r20            ; Coloca o resultado desta chamada em r18
    rjmp retorna_resultado  ; Vai devolver o resultado pela pilha

caso_k_igual_1:
    mov r18, r16            ; Para K=1, o resultado é N
    rjmp retorna_resultado  ; Vai devolver N pela pilha

caso_k_igual_n:
    ldi r18, 1              ; Para K=N, o resultado é 1

retorna_resultado:
    pop r24                 ; Retira o byte baixo do endereço de retorno guardado
    pop r25                 ; Retira o byte alto do endereço de retorno guardado

    push r18                ; Coloca o resultado na pilha para quem chamou
    push r25                ; Restaura o byte alto do endereço de retorno
    push r24                ; Restaura o byte baixo do endereço de retorno
    ret                     ; Retorna; o resultado permanece na pilha
