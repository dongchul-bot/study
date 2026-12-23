db = {"promis9" : "1234"}

def login():
    while True:     
        user_id = input("아이디입력")
        password = input("비밀번호입력")

        if user_id in db and db[user_id] ==password:
            print("로그인성공")
            break
        else:
            print("아이디 또는 비밀번호가 틀렸습니다")
            print("다시입력해주세요")


def ini_read(name): #기변 변수를 넣어서 물러올 파일을  바꿀수 있음 007
    with open(f"name", 'r', encoding='utf-8') as f: #007
               damage = f.readlines()
               damage = [int(1) for 1 in damage]
    return damage #리스트가 들어감

class DemoAdvenger(): #005
    def _ini_(self): #007
       
       self.damagelist = ini_read("DemoAdvenger")
        
    def _1st_skill(self):
       for i in range(2):
           print(f"데미지{self.damagelist[0]}") #007 

    def _2nd_skill(self):
       for i in range(3):
           print("데미지{"self.damagelist[0]}"))  

class Lete(): 
    def _ini_(self): #007
            self.damagelist = ini_read("Lete")
        
    def _1st_skill(self):
       for i in range(2):
           print("데미지{"self.damagelist[0]}") 
    def _1st_skill(self):
       for i in range(2):
           print("데미지{"self.damagelist[0]}") 
 

def choice():
    while True: #006
        i = input("캐릭터를 선택해주세요")
        if i == '데몬어벤저':
            return DemoAdvenger()
        elif i == '레테':
             return Lete()
        else:
            print("없는 캐릭터입니다")
            print("다시 입력해주세요")



def main(charic): #002    

        print('입력을 해주세요')
        i = input()

    if i == '1':
        print("전진") 

    elif i == '2':
        print("후진")

    elif i == '3':     
        print("점프") 

    elif i == '4':
        print("하단점프")

    elif i == '5':
        print("공격")

    elif i == 'q':        
        charic._1st_skill()

    elif i == 'w':
        charic._2nd_skill()

    elif i  == '0': #003
        return 0

if __name__ == '__main__': #002 실행구문에 함수를물려서 처음보는 코드를 함수를 추적하며 파악한다
    login() #004
    charic = choice()

    flag =  True 

    while flag : 
        main_ = main(charic)
        if main_ == 0: 
            flag = False

    print("게임을 종료합니다")  #003



   