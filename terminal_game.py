class Player:
    def __init__(self , name , attack_range , hp , damage):
        self.name = name
        self.attack_range = attack_range
        self.hp = hp
        self.damage = damage
        
    def info(self):
        print(f"player name : {self.name}\nattack range : {self.attack_range}\nHP : {self.hp}\ndamage : {self.damage}")
    
class Enemy(Player):
    def __init__(self , name , attack_range , hp , damage):
        super().__init__(name , attack_range , hp , damage)
    
    def info(self):
        print(f"enemy name : {self.name}\nattack range : {self.attack_range}\nHP : {self.hp}\ndamage : {self.damage}")
        
        
def p_a_t_e(p_o , e_o):
    while True:
        p_dam = p_o.damage
        e_dam = e_o.damage
        if p_o.attack_range == "long":
            if e_o.attack_range == "short":
                p_dam *= 2
            else:
                pass
        else:
            pass
        
        e_o.hp -= p_dam

        if e_o.attack_range == "long":
            if p_o.attack_range == "short":
                e_dam *= 2
            else:
                pass
        else:
            pass
        
        p_o.hp -= e_dam
        
        if p_o.hp <= 0:
            print("")
            print("you lose")
            break
            
        elif e_o.hp <= 0:
            print("")
            print("you win in this level")
            break
            
    return [p_o , e_o]


p1 = Player("super archer" , "long" , 2500 , 350)
p2 = Player("mega knight" , "short" , 12000 , 150)

e1 = Enemy("giant spider" , "short" , 750 , 100)
e2 = Enemy("gablin" , "short" , 700 , 150)
e3 = Enemy("dead knight" , "long" , 1400 , 225)
e4 = Enemy("count dracula" , "short" , 3000 , 100)
e5 = Enemy("last dradon" , "short" , 5000 , 300)


a = input("witch character do you want ? ")

if a == "1":
    chosed_charecter = p1
    p1.info()
    
    print(r"""  
               (
                \
                 )
            ##-------->       
                 )
                /
               (
       """)
    
if a == "2":
    chosed_charecter = p2
    p2.info()
    
    print(r"""
               ^
              |.|
              |||
              |||
              |||
              |||
              |||
            __|||_
            `----.`
               ||  ))
               |'-',
               '- 
          """)
    
b = input("You are walking through a forest, and suddenly you come to a fork in the road. First path leads you to a deserted village, and the second path leads you to the cabin of a wicked goblin. Which path do you take?")

if b == "1":
    print(r"""
            ____                      ,
          /---.'.__             ____//
               '--.\           /.---'
          _______  \\         //
        /.------.\  \|      .'/  ______
       //  ___  \ \ ||/|\  //  _/_----.\__
      |/  /.-.\  \ \:|< >|// _/.'..\   '--'
         //   \'. | \'.|.'/ /_/ /  \\
        //     \ \_\/" ' ~\-'.-'    \\
       //       '-._| :H: |'-.__     \\
      //           (/'==='\)'-._\     ||
      ||                        \\    \|
      ||                         \\    '
      |/                          \\
                                   ||
                                   ||
                                   \\
                                    '
          """)
    e1.info()
    p_a_t_e(chosed_charecter , e1)
    print("")
    print("your new HP" , chosed_charecter.hp)
    print("")
    
    c = input("From one of the village houses, a giant spider emerged. After fighting it, you reached another fork in the road. The first path leads you to a church, and the second path leads you to a limestone cave. Which way do you go?")
    if c == "1":
        print(r"""
             .
            -|-
             |
            /A\
           //^\\
         ,// _ \\,
         |/`/_\`\|
          |  ,  |
          | /^\ |
          |//'\\|
        ,//` _ `\\,
      ,//` .'|'. `\\,
    ,//`   |-|-|   `\\,
  ,//`     [_|_]     `\\,
  |/T                 T\|
    |  _   __ __   _  |
    | /_\ |  |  | /_\ |
    | |_| | .|. | |_| |
    |     |__|__|     |
    '----[_______]----'
          =======
         ======
      ======
              """)
        chosed_charecter.damage *= 2
        print("")
        print("your new damage" , chosed_charecter.damage)
        print("")        
        e = input("In the church, you encounter a priest. After speaking with him, your fighting spirit increases. Upon leaving the church, for the third time, you come to a fork in the road. The first path is a foggy road with a sign next to it saying 'Exit from the forest', but the second path leads to a large and ominous castle. Which path do you choose?")       
        if e == "1":
            print(f"At the end of the road, a man dressed in black is standing.\nWho is he? Why is he holding a scythe in his hand?\nOh!\nHe is Ripper.")
        elif e == "2":
            print(r"""
               T~~
               |
              /"\
      T~~     |'| T~~
  T~~ |    T~ WWWW|
  |  /"\   |  |  |/\T~~
 /"\ WWW  /"\ |' |WW|
WWWWW/\| /   \|'/\|/"\
|   /__\/]WWW[\/__\WWWW
|"  WWWW'|I_I|'WWWW'  |
|   |' |/  -  \|' |'  |
|'  |  |LI=H=LI|' |   |
|   |' | |[_]| |  |'  |
|   |  |_|###|_|  |   |
'---'--'-/___\-'--'---'
                  """)
            print(f"You realized in the castle that you are not alone there. So who is in the castle?\nDracula!")
            e4.info()
            p_a_t_e(chosed_charecter , e4)
            print("")
            print("your new HP" , chosed_charecter.hp)
            print("")
            
            f = input("After fighting Dracula, once again you reach a fork in the road. The first path is a foggy road with a sign pointing to it that says 'Exit from the forest.' and the second path leads you toward a mountain peak from which hellish flames can be seen. Which path do you choose?")
            if f == "1":
                print(f"At the end of the road, a man dressed in black is standing.\nWho is he? Why is he holding a scythe in his hand?\nOh!\nHe is Ripper.")
            elif f == "2":
                print(f"From within the flames, a huge creature can be seen.\nOh, the last dragon!")
                e5.info()
                p_a_t_e(chosed_charecter , e5)
                print("game was finished , part 2 ; coming soon")
                
                
            
    elif c == "2":
        print(r"""                                                          
      __ _ _________                 
     (  ~   !  !    )                                                            
     |  !       *   \                                                            
     |               \                                                            
     |                \                                                            
     (____~___-_~__ - `)                                                                                                                                           
              """)
        chosed_charecter.hp -= 2000
        chosed_charecter.damage //= 2
        chosed_charecter.info()
        
        e = input("Inside the limestone cave, a number of stalactites fell on you, causing injuries and a loss of your fighting spirit. After exiting the cave, for the third time, you reach a fork in the road. The first path leads you toward the large and ominous castle, and the second path is an uphill trail leading to the mountain peak. Which path do you choose?")       
        if e == "1":
            print(r"""
               T~~
               |
              /"\
      T~~     |'| T~~
  T~~ |    T~ WWWW|
  |  /"\   |  |  |/\T~~
 /"\ WWW  /"\ |' |WW|
WWWWW/\| /   \|'/\|/"\
|   /__\/]WWW[\/__\WWWW
|"  WWWW'|I_I|'WWWW'  |
|   |' |/  -  \|' |'  |
|'  |  |LI=H=LI|' |   |
|   |' | |[_]| |  |'  |
|   |  |_|###|_|  |   |
'---'--'-/___\-'--'---'
                  """)
            print(f"You realized in the castle that you are not alone there. So who is in the castle?\nDracula!")
            e4.info()
            p_a_t_e(chosed_charecter , e4)
            print("")
            print("your new HP" , chosed_charecter.hp)
            print("")
            
            g = input("After fighting Dracula, once again you reach a fork in the road. The first path is a foggy road with a sign pointing to it that says 'Exit from the forest.' and the second path leads you toward a mountain peak from which hellish flames can be seen. Which path do you choose?")
            if g == "1":
                print(f"At the end of the road, a man dressed in black is standing.\nWho is he? Why is he holding a scythe in his hand?\nOh!\nHe is Ripper.")
            elif g == "2":
                print(f"From within the flames, a huge creature can be seen.\nOh, the last dragon!")
                e5.info()
                p_a_t_e(chosed_charecter , e5)
                print("game was finished , part 2 coming soon")
                
            
        elif e == "2":
            print(f"On the slope leading to the peak, a cloaked man holding a sword can be seen. Who is he?\nThe Death Knight!")
            e3.info()
            p_a_t_e(chosed_charecter , e3)
            print("")
            print("your new HP" , chosed_charecter.hp)
            print("")
            
            f = input("After fighting Death Knight, once again you reach a fork in the road. The first path is a foggy road with a sign pointing to it that says 'Exit from the forest.' and the second path leads you toward a mountain peak from which hellish flames can be seen. Which path do you choose?")
            if f == "2":
                print(f"From within the flames, a huge creature can be seen.\nOh, the last dragon!")
                e5.info()
                p_a_t_e(chosed_charecter , e5)
                print("game was finished , part 2 coming soon")
            elif f == "1":
                print(f"At the end of the road, a man dressed in black is standing.\nWho is he? Why is he holding a scythe in his hand?\nOh!\nHe is Ripper.")
    
if b == "2":
    e2.info()
    p_a_t_e(chosed_charecter , e2)
    print("")
    print("your new HP" , chosed_charecter.hp)
    print("")
    
    d = input("After fighting the goblin and leaving his cabin, you again reached a fork in the road. The first path leads you to a limestone cave, and the second path leads you to a river. Which way do you choose?")
    if d == "1":
        print(r"""                                                          
      __ _ _________                 
     (  ~   !  !    )                                                            
     |  !       *   \                                                            
     |               \                                                            
     |                \                                                            
     (____~___-_~__ - `)                                                                                                                                           
              """)
        chosed_charecter.hp -= 2000
        chosed_charecter.damage //= 2
        chosed_charecter.info()
        
        e = input("Inside the limestone cave, a number of stalactites fell on you, causing injuries and a loss of your fighting spirit. After exiting the cave, for the third time, you reach a fork in the road. The first path leads you toward the large and ominous castle, and the second path is an uphill trail leading to the mountain peak. Which path do you choose?")       
        if e == "1":
            print(r"""
               T~~
               |
              /"\
      T~~     |'| T~~
  T~~ |    T~ WWWW|
  |  /"\   |  |  |/\T~~
 /"\ WWW  /"\ |' |WW|
WWWWW/\| /   \|'/\|/"\
|   /__\/]WWW[\/__\WWWW
|"  WWWW'|I_I|'WWWW'  |
|   |' |/  -  \|' |'  |
|'  |  |LI=H=LI|' |   |
|   |' | |[_]| |  |'  |
|   |  |_|###|_|  |   |
'---'--'-/___\-'--'---'
                  """)
            print(f"You realized in the castle that you are not alone there. So who is in the castle?\nDracula!")
            e4.info()
            p_a_t_e(chosed_charecter , e4)
            print("")
            print("your new HP" , chosed_charecter.hp)
            print("")

            
            g = input("After fighting Dracula, once again you reach a fork in the road. The first path is a foggy road with a sign pointing to it that says 'Exit from the forest.' and the second path leads you toward a mountain peak from which hellish flames can be seen. Which path do you choose?")
            if g == "1":
                print(f"At the end of the road, a man dressed in black is standing.\nWho is he? Why is he holding a scythe in his hand?\nOh!\nHe is Ripper.")
            elif g == "2":
                print(f"From within the flames, a huge creature can be seen.\nOh, the last dragon!")
                e5.info()
                p_a_t_e(chosed_charecter , e5)
                print("game was finished , part 2 coming soon")
                
            
        elif e == "2":
            print(f"On the slope leading to the peak, a cloaked man holding a sword can be seen. Who is he?\nThe Death Knight!")
            e3.info()
            p_a_t_e(chosed_charecter , e3)
            print("")
            print("your new HP" , chosed_charecter.hp)
            print("")

            
            f = input("After fighting Death Knight, once again you reach a fork in the road. The first path is a foggy road with a sign pointing to it that says 'Exit from the forest.' and the second path leads you toward a mountain peak from which hellish flames can be seen. Which path do you choose?")
            if f == "2":
                print(f"From within the flames, a huge creature can be seen.\nOh, the last dragon!")
                e5.info()
                p_a_t_e(chosed_charecter , e5)
                print("game was finished , part 2 coming soon")
            elif f == "1":
                print(f"At the end of the road, a man dressed in black is standing.\nWho is he? Why is he holding a scythe in his hand?\nOh!\nHe is Ripper.")
                
    elif d == "2":
        print(r"""                                                                                           
  ________-  __~---_______                                                                 
~--__ --~__~__-___~_____-~~__                                                       
__ --_-~_--_-_-_-_-____-__--~                                                       
_____-___--__-__-___--____~___--                                                      
  _____ ~ ~ __- -~__~~___--~_    
              """)
        chosed_charecter.hp += 2000
        print("")
        print("your new HP" , chosed_charecter.hp)
        print("")
        
        h = input("By the river, there were some fruits that healed your wounds. After crossing the river, for the third time, you came to a fork in the road. The first path leads uphill toward the mountain peak, and the second path is a foggy road with a sign pointing to it that says 'Exit from the forest.' Which way do you go?")
        if h == "1":
            print(f"On the slope leading to the peak, a cloaked man holding a sword can be seen. Who is he?\nThe Death Knight!")
            e3.info()
            p_a_t_e(chosed_charecter , e3)
            print("")
            print("your new HP" , chosed_charecter.hp)
            print("")

            
            i = input("After fighting Death Knight, once again you reach a fork in the road. The first path is a foggy road with a sign pointing to it that says 'Exit from the forest.' and the second path leads you toward a mountain peak from which hellish flames can be seen. Which path do you choose?")
            if i == "2":
                print(f"From within the flames, a huge creature can be seen.\nOh, the last dragon!")
                e5.info()
                p_a_t_e(chosed_charecter , e5)
                print("game was finished , part 2 coming soon")
            elif i == "1":
                print(f"At the end of the road, a man dressed in black is standing.\nWho is he? Why is he holding a scythe in his hand?\nOh!\nHe is Ripper.")
        
        elif h == "2":
            print(f"At the end of the road, a man dressed in black is standing.\nWho is he? Why is he holding a scythe in his hand?\nOh!\nHe is Ripper.")
        