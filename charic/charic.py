
def ini_read(name): 
   
    try: #시도

        with open(f"charic/{name}.ini", 'r', encoding = 'utf-8') as f:
            damage = f.readlines() #리스트 
            damage = [int(i) for i in damage]
        return damage
    except:
        with open(f"charic/{name}.ini", 'r', encoding = 'utf-8') as f:
            for i in range(3):
                    f.write('0\n') 
        return[0, 0, 0]


class Interface():#인터페이스 밑에 함수명을 똑같이 
    def __init__(self):
        self.damagelist = None
    def _1st_skill(self):
        pass
    def _2nd_skill(self):
        pass
    def _3rd_skill(self):
        pass 

class DemonAvenger(): #005 
    def __init__(self):
        self.damagelist = ini_read("DemonAvenger")
    
    def _1st_skill(self):
        for i in range(2):
            print(f"데미지{self.damagelist[0]}") #007

    def _2nd_skill(self):
        for i in range(3):
            print(f"데미지{self.damagelist[1]}") #007
    def _3rd_skill(self):
            for i in range(3):
                print(f"데미지{self.damagelist[2]}") #007

class Lete():
    def __init__(self):
        self.damagelist = ini_read("Lete")

class Len ():
    def __init__(self):
        self.damagelist = ini_read("Len")
     
    def _1st_skill(self):
        for i in range(2):
            print(f"렌{self.damagelist[0]}") #007
    
    def _2nd_skill(self):
        for i in range(3):
            print(f"렌{self.damagelist[1]}") #007
    def _3rd_skill(self):
        for i in range(3):
            print(f"렌{self.damagelist[2]}") #007
    
    