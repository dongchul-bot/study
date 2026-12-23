from charic.charic import *
#import부분에서 클래스나 함수를 가져올수 있음
# charic.py에서 DemonAvenger Lete 를 가져옴

db = {"fromis9": "1234"}

def login(): #004
    while True:
        user_id = input("아이디: ")
        password = input("비밀번호: ")

        if user_id in db and db[user_id] == password:
            print("로그인 성공")
            break
        else:
            print("아이디 또는 비밀번호가 틀렸습니다.")
            print("다시 입력해주세요.")



def choice():
    while True:   #006
        i = input("캐릭터를 선택해주세요")
        if i == '데몬어벤져':
            return DemonAvenger()
        elif i == '레테':
            return Lete()
        else:
            print("없는 캐릭터입니다.")
            print("다시 입력해주세요.")
        

def main(charic): #002

    print('입력을 해주세요') #001
    i = input()

    
    if i == '1':
        print("전진")
    elif i == '2':
        print("후진")
    elif i == '3':
        print("점프")
    elif i == '4':
        print('하단 점프')
    elif i == '5':
        print('공격')
    elif i == 'q': #005
        charic._1st_skill()
    elif i == 'w':
        charic._2nd_skill()
    elif i == 'e':
        charic._3rd_skill()


    elif i == '0': #003
        return 0



if __name__ == '__main__': #002 실행 구문

    login() #004
    charic = choice()

    flag = True
    while flag:
        main_ = main(charic) #실행구문에 함수를 물려서 처음보는 코드를 함수를 추적하며 파악함 #005
        #다른 입력이면 main_ = None
        if main_ == 0:
            flag = False    
    print("게임을 종료합니다.") #003
