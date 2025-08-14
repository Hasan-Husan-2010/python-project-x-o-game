# CLI - Command Line Interface

# Uyga vazifani yecha olmasa:
# Yechim topilmadi:
# 1) Internet resurslaridan foydanalish: Just Google it

# x-o game yasash

sonlar = 1,2,3,4,5,6,7,8,9
a,b,c,d,e,f,g,h,i = sonlar
while True:
    print(a,"|", b,"|", c)
    print(d,"|", e,"|", f)
    print(g,"|", h,"|", i)
    x = int(input("x:"))
    if x == a:
        a = "x"
    elif x == b:
        b = "x" 
    elif x == c:
        c = "x"
    elif x == d:
        d = "x"
    elif x == e:
        e = "x"
    elif x == f:
        f = "x"
    elif x == g:
        g = "x"
    elif x == h:
        h = "x"
    elif x == i:
        i = "x"
    if a == b == c or g == h == i or a == e == i or c == e == g or a == d == g or c == f == i or b == e == h or d == e == f:
        print("x yutdi")
        break
    print(a,"|", b,"|", c)
    print(d,"|", e,"|", f)
    print(g,"|", h,"|", i)

    o = int(input("o:"))
    if o == a:
        a = "o"
    elif o == b:
        b = "o"
    elif o == c:
        c = "o"
    elif o == d:
        d = "o"
    elif o == e:
        e = "o"
    elif o == f:
        f = "o"
    elif o == g:
        g = "o"
    elif o == h:
        h = "o"
    elif o == i:
        i = "o"  
    if a == b == c or g == h == i or a == e == i or c == e == g or a == d == g or c == f == i or b == e == h or d == e == f:
        print("o yutdi")
        break