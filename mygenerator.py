import random
def generator_captcha():
    d=list(range(10))
    ds=list(map(str,d))
    a=[chr(i) for i in range(65,91)]
    li_d=random.choices(ds,k=2)
    li_a=random.choices(a,k=2)
    li_cap=li_d+li_a
    random.shuffle(li_cap)

    cap='  '.join(li_cap)
    return cap


import random
def generator_password():
    d=list(range(10))
    ds=list(map(str,d))
    a=[chr(i) for i in range(65,91)]
    li_d=random.choices(ds,k=3)
    li_a=random.choices(a,k=3)
    li_password=li_d+li_a
    random.shuffle(li_password)

    pwd=''.join(li_password)
    return pwd
