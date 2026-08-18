assume cs:codeseg
codeseg segment
    mov ax,0012h
    mov bx,0456h
    add ax,bx
    add ax,ax

    mov ax,4c00h
    int 21h


codeseg ends

end

