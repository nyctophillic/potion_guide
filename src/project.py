import pygame

def main():
    pygame.init() ###### starts pygame
    bounds = (1024, 1024)
    window = pygame.display.set_mode(bounds)
    pygame.display.set_caption('The Simple Guide to Potion Making - Zoe Mauldin')
    bg= pygame.image.load(r'assets\start.png')
    FPS_CLOCK = pygame.time.Clock()
    start=True
    potions=False
    potType=False
    types=False
    possible=''
    NSL=''
    potName=''
    brewing=False
    brewing2=False
    ingredients=False
    potMod=''
    count = 0

    while start:
        window.blit(bg, (0, 0))  
        left,middle,right=pygame.mouse.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE or event.type == pygame.QUIT:
                start = False
                pygame.quit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                start = False
                potions= True
        pygame.display.flip() ####### updates screen
        FPS_CLOCK.tick(30)

    while potions:
        bg= pygame.image.load(r'assets\potions.png')
        window.blit(bg, (0, 0))  
        x, y = pygame.mouse.get_pos()
        left,middle,right=pygame.mouse.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE or event.type == pygame.QUIT:
                potions = False
                pygame.quit()
    ## potion 
            if x>260 and x<505 and y>0 and y<255 and left:   #### p1
                possible='en'
                potions=False
                potType=True
                potName='healing'
            if x>505 and x<760 and y>0 and y<255 and left:   #### p2
                possible='ex'
                potions=False
                potType=True
                potName='fireRes'
            if x>760 and x<1024 and y>0 and y<255 and left:   #### p3
                possible='b'
                potions=False
                potType=True
                potName='regen'
                
            if x>0 and x<260 and y>255 and y<515 and left:   #### p4
                possible='b'
                potions=False
                potType=True
                potName='strength'
            if x>260 and x<505 and y>255 and y<515 and left:   #### p5
                possible='b'
                potions=False
                potType=True
                potName='swift'
            if x>505 and x<760 and y>255 and y<515 and left:   #### p6
                possible='ex'
                potions=False
                potType=True
                potName='night'
            if x>760 and x<1024 and y>255 and y<515 and left:   #### p7
                possible='ex'
                potions=False
                potType=True
                potName='invis'
                
            if x>0 and x<260 and y>515 and y<770 and left:   #### p8
                possible='ex'
                potions=False
                potType=True
                potName='water'
            if x>260 and x<505 and y>515 and y<770 and left:   #### p9
                possible='b'
                potions=False
                potType=True
                potName='leap'
            if x>505 and x<760 and y>515 and y<770 and left:   #### p10
                possible='ex'
                potions=False
                potType=True
                potName='slowFall'
            if x>760 and x<1024 and y>515 and y<770 and left:   #### p11
                possible='b'
                potions=False
                potType=True
                potName='poison'
                
            if x>0 and x<260 and y>770 and y<1024 and left:   #### p12
                potNum='12'
                possible='ex'
                potions=False
                potType=True
                potName='weak'
            if x>260 and x<505 and y>770 and y<1024 and left:   #### p13
                possible='en'
                potions=False
                potType=True
                potName='harming'
            if x>505 and x<760 and y>770 and y<1024 and left:   #### p14
                possible='b'
                potions=False
                potType=True
                potName='slow'
            if x>760 and x<1024 and y>770 and y<1024 and left:   #### p15
                possible='b'
                potions=False
                potType=True
                potName='turtle'
                
        
        pygame.display.flip()
        FPS_CLOCK.tick(30)
    print(potName)

    while potType:
        pygame.event.pump()
        bg= pygame.image.load(r'assets\type.png')
    
        x, y = pygame.mouse.get_pos()
        left,middle,right=pygame.mouse.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE or event.type == pygame.QUIT:
                potType = False
                pygame.quit()

            if x>85 and x<345 and y>352 and y<608 and left:   #### nor
                NSL='normal'
                potType=False
                types=True
            if x>385 and x<640 and y>352 and y<608 and left:   #### splash
                NSL='splash'
                potType=False
                types=True
            if x>680 and x<935 and y>352 and y<608 and left:   #### Linger
                NSL='lingering'
                potType=False
                types=True
        
                
        window.blit(bg, (0, 0))   
        pygame.display.flip()
        FPS_CLOCK.tick(30)


    print(NSL)
    while types:
        pygame.event.pump()
        x, y = pygame.mouse.get_pos()
        left,middle,right=pygame.mouse.get_pressed()
        for event in pygame.event.get():
            if possible == 'b':
                bg= pygame.image.load(r'assets\noneEnEx.png')
                if x>85 and x<345 and y>352 and y<608 and left:   #### enhance
                    potMod='enhance'
                    brewing=True
                    types=False
                    
                if x>385 and x<640 and y>352 and y<608 and left:   #### normal
                    potMod='none'
                    brewing=True
                    types=False
                    
                if x>680 and x<935 and y>352 and y<608 and left:   #### extend
                    potMod='extend'
                    brewing=True
                    types=False

                    
            if possible == 'en':
                bg= pygame.image.load(r'assets\noneEn.png')
                if x>230 and x<488 and y>354 and y<608 and left:   #### normal
                    potMod='none'
                    brewing=True
                    types=False
                    
                if x>530 and x<795 and y>354 and y<608 and left:   #### enhance
                    potMod='enhance'
                    brewing=True
                    types=False


            if possible == 'ex':
                bg= pygame.image.load(r'assets\noneEx.png')
                if x>230 and x<488 and y>354 and y<608 and left:   #### normal
                    potMod='none'
                    brewing=True
                    types=False
                    
                if x>530 and x<795 and y>354 and y<608 and left:   #### extend
                    potMod='extend'
                    brewing=True
                    types=False

            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE or event.type == pygame.QUIT:
                potions = False
                pygame.quit()
        window.blit(bg, (0, 0))
        pygame.display.flip()
        FPS_CLOCK.tick(30)


    print(potMod)
    while brewing:
        
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE or event.type == pygame.QUIT:
                brewing = False
                pygame.quit()

            if potName=='weak':
                bg= pygame.image.load(r'assets\brewingWeak.png')
            else:
                bg= pygame.image.load(r'assets\brewing.png')
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE and not NSL=='normal':
                brewing= False
                brewing2=True
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE and NSL=='normal':
                brewing= False
                ingredients=True
                
        window.blit(bg, (0, 0))  
        pygame.display.flip()
        FPS_CLOCK.tick(30)


    while brewing2:
        
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE or event.type == pygame.QUIT:
                brewing2 = False
                pygame.quit()

            if NSL=='splash':
                bg= pygame.image.load(r'assets\splash.png')
            if NSL=='lingering':
                bg= pygame.image.load(r'assets\linger.png')
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                brewing2= False
                ingredients=True
                
        window.blit(bg, (0, 0))  
        pygame.display.flip()
        FPS_CLOCK.tick(30)


    while ingredients:
        
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE or event.type == pygame.QUIT:
                ingredients = False
                pygame.quit()

            if potName=='healing' and potMod=='none':
                bg= pygame.image.load(r'assets\heal.png')
            if potName=='healing' and potMod=='enhance':
                bg= pygame.image.load(r'assets\healEn.png')

            if potName=='fireRes' and potMod=='none':
                bg= pygame.image.load(r'assets\fire.png')
            if potName=='fireRes' and potMod=='extend':
                bg= pygame.image.load(r'assets\fireEx.png')

            if potName=='regen' and potMod=='none':
                bg= pygame.image.load(r'assets\regen.png')
            if potName=='regen' and potMod=='enhance':
                bg= pygame.image.load(r'assets\regenEn.png')
            if potName=='regen' and potMod=='extend':
                bg= pygame.image.load(r'assets\regenEx.png')

            if potName=='strength' and potMod=='none':
                bg= pygame.image.load(r'assets\str.png')
            if potName=='strength' and potMod=='enhance':
                bg= pygame.image.load(r'assets\strEn.png')
            if potName=='strength' and potMod=='extend':
                bg= pygame.image.load(r'assets\strEx.png')

            if potName=='swift' and potMod=='none':
                bg= pygame.image.load(r'assets\swift.png')
            if potName=='swift' and potMod=='enhance':
                bg= pygame.image.load(r'assets\swiftEn.png')
            if potName=='swift' and potMod=='extend':
                bg= pygame.image.load(r'assets\swiftEx.png')

            if potName=='night' and potMod=='none':
                bg= pygame.image.load(r'assets\night.png')
            if potName=='night' and potMod=='extend':
                bg= pygame.image.load(r'assets\nightEx.png')


            if potName=='invis' and potMod=='none':
                bg= pygame.image.load(r'assets\invis.png')
            if potName=='invis' and potMod=='extend':
                bg= pygame.image.load(r'assets\invisEx.png')

            if potName=='water' and potMod=='none':
                bg= pygame.image.load(r'assets\water.png')
            if potName=='water' and potMod=='extend':
                bg= pygame.image.load(r'assets\waterEx.png')

            if potName=='leap' and potMod=='none':
                bg= pygame.image.load(r'assets\leap.png')
            if potName=='leap' and potMod=='enhance':
                bg= pygame.image.load(r'assets\leapEn.png')
            if potName=='leap' and potMod=='extend':
                bg= pygame.image.load(r'assets\leapEx.png')

            if potName=='slowFall' and potMod=='none':
                bg= pygame.image.load(r'assets\slowFall.png')
            if potName=='slowFall' and potMod=='extend':
                bg= pygame.image.load(r'assets\slowFallEx.png')

            if potName=='poison' and potMod=='none':
                bg= pygame.image.load(r'assets\poison.png')
            if potName=='poison' and potMod=='enhance':
                bg= pygame.image.load(r'assets\poisonEn.png')
            if potName=='poison' and potMod=='extend':
                bg= pygame.image.load(r'assets\poisonEx.png')

            if potName=='weak' and potMod=='none':
                bg= pygame.image.load(r'assets\weak.png')
            if potName=='weak' and potMod=='extend':
                bg= pygame.image.load(r'assets\weakEx.png')

            if potName=='harming' and potMod=='none':
                bg= pygame.image.load(r'assets\harm.png')
            if potName=='harming' and potMod=='enhance':
                bg= pygame.image.load(r'assets\harmEn.png')

            if potName=='slow' and potMod=='none':
                bg= pygame.image.load(r'assets\slow.png')
            if potName=='slow' and potMod=='enhance':
                bg= pygame.image.load(r'assets\slowEn.png')
            if potName=='slow' and potMod=='extend':
                bg= pygame.image.load(r'assets\slowEx.png')

            if potName=='turtle' and potMod=='none':
                bg= pygame.image.load(r'assets\turtle.png')
            if potName=='turtle' and potMod=='enhance':
                bg= pygame.image.load(r'assets\turtleEn.png')
            if potName=='turtle' and potMod=='extend':
                bg= pygame.image.load(r'assets\turtleEx.png')
                

            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                end= True
                ingredients=False   
        window.blit(bg, (0, 0))   
        pygame.display.flip()
        FPS_CLOCK.tick(30)

    while end:
        bg= pygame.image.load(rf'assets\end_animated\end_{count}.png')
        window.blit(bg, (0, 0))
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE or event.type == pygame.QUIT:
                end = False
                pygame.quit()
        if count < 5:
            count += 1
        if count >= 5:
            count = 0
        pygame.time.delay(100)
        FPS_CLOCK.tick(30)
    pygame.quit()

if __name__ == "__main__":
    main()
