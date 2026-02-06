import pygame
import random
import sys
import os
import pygame.time
import remi.gui as gui
from remi import start, App
import threading
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

PICTURE_ROOT_DIR = os.getenv("PICTURE_ROOT_DIR", 'D:\\work_zxt\\code\\tu')
SCREENSIZE = (800,600)
BACKGROUNDCOLOR = (255, 255, 255) 
FONTPATH = 'C:/Windows/Fonts/simhei.ttf'
RED = (255, 0, 0)
BLUE = (0, 0, 255) 
NUMRANDOM = 1000
BLACK = (0, 0, 0)
clock = pygame.time.Clock()
def isGomeOver(board, size):
    assert isinstance(size, int)
    num_cells = size * size
    for i in range(num_cells - 1):  # 只检查前 num_cells-1 个数字
        if board[i] != i:
            return False
    return True 
def MoveR(board,blank_cell_idx,num_cols):
    if blank_cell_idx%num_cols==0:
        return blank_cell_idx
    board[blank_cell_idx],board[blank_cell_idx-1] = board[blank_cell_idx-1],board[blank_cell_idx]
    return blank_cell_idx-1
def MoveL(board,blank_cell_idx,num_cols):
    if (blank_cell_idx+1)%num_cols==0:
        return blank_cell_idx
    if blank_cell_idx + 1 < len(board): 
        board[blank_cell_idx], board[blank_cell_idx + 1] = board[blank_cell_idx + 1], board[blank_cell_idx]
        return blank_cell_idx + 1
    else:
        return blank_cell_idx  # 如果越界，不移动
def MoveD(board,blank_cell_idx,num_cols):
    if blank_cell_idx<num_cols:
        return blank_cell_idx
    board[blank_cell_idx],board[blank_cell_idx-num_cols] = board[blank_cell_idx-num_cols],board[blank_cell_idx]
    return blank_cell_idx-num_cols
def MoveU(board,blank_cell_idx,num_rows,num_cols):
    if blank_cell_idx>=(num_rows-1)*num_cols:
        return blank_cell_idx
    board[blank_cell_idx],board[blank_cell_idx+num_cols] = board[blank_cell_idx+num_cols],board[blank_cell_idx]
    return blank_cell_idx+num_cols
def ShowEndinterface(screen,wight,height):
    screen.fill(BACKGROUNDCOLOR)
    font = pygame.font.Font(FONTPATH,wight//15)
    title = font.render("恭喜完成拼图！",True,(233,150,122))
    rect = title.get_rect()
    rect.midtop = (wight/2,height/2.5)
    screen.blit(title,rect)
    pygame.display.update()
    while True:
        for event in pygame.event.get():
            if (event.type == pygame.QUIT) or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                pygame.quit()
                sys.exit()
        pygame.display.update()
def ShowStartinterface(screen,width,height):
    screen.fill(BACKGROUNDCOLOR)
    tfont = pygame.font.Font(FONTPATH,width//10)
    cfont = pygame.font.Font(FONTPATH,width//25)
    title = tfont.render("拼图游戏",True,RED)
    content1 = cfont.render("按左上角1或2或3键开始游戏",True,BLUE)
    content2 = cfont.render("3为5*5，2为4*4，1为3*3",True,BLUE)
    trect = title.get_rect()
    trect.midtop = (width/2,height/10)
    crect1 = content1.get_rect()
    crect1.midtop = (width/2,width/2.2)
    crect2 = content2.get_rect()
    crect2.midtop = (width/2,height/1.2)
    screen.blit(title,trect)
    screen.blit(content1,crect1)
    screen.blit(content2,crect2)
    pygame.display.update()
def CreateBoard(num_rows,num_cols,num_cells):
    board = []
    for (i) in range(num_cells):
        board.append(i)
    blank_cell_idx = num_cells-1
    board[blank_cell_idx] = -1
    for i in range(NUMRANDOM):
        direction = random.randint(0,3)
        if direction == 0:
            blank_cell_idx = MoveL(board,blank_cell_idx,num_cols)
        elif direction == 1:
            blank_cell_idx = MoveR(board,blank_cell_idx,num_cols)
        elif direction == 2:
            blank_cell_idx = MoveU(board,blank_cell_idx,num_rows,num_cols)
        elif direction == 3:
            blank_cell_idx = MoveD(board,blank_cell_idx,num_cols)
    return board,blank_cell_idx
def GetlmagePath(rootdir):
    imagenames = os.listdir(rootdir)
    assert len(imagenames)>0
    return os.path.join(rootdir,random.choice(imagenames))
def pin():
    pygame.init()
    game_img_used = pygame.image.load(GetlmagePath(PICTURE_ROOT_DIR))
    game_img_used = pygame.transform.scale(game_img_used,SCREENSIZE)
    game_img_used_rect = game_img_used.get_rect()
    screen = pygame.display.set_mode(SCREENSIZE)
    pygame.display.set_caption("拼图游戏")
    is_running = True
    size = None
    while is_running:
        if size is None:
            ShowStartinterface(screen, game_img_used_rect.width, game_img_used_rect.height)
            for event in pygame.event.get():
                if (event.type == pygame.QUIT) or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_1:
                        size = 3
                    elif event.key == pygame.K_2:
                        size = 4
                    elif event.key == pygame.K_3:
                        size = 5
            if size != None:
                num_rows,num_cols = size,size
                num_cells = size*size
                cell_width = game_img_used_rect.width//num_cols
                cell_height = game_img_used_rect.height//num_rows
                max_attempts = 100  # 限制最大尝试次数
                attempts = 0
                while attempts < max_attempts:
                    game_board,blank_cell_idx = CreateBoard(num_rows,num_cols,num_cells)
                    if not isGomeOver(game_board,size):
                        break  # 成功生成非完成状态，跳出循环
                    attempts += 1
        else:
            for event in pygame.event.get():
                if (event.type == pygame.QUIT) or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if (event.key == pygame.K_LEFT or event.key == ord('a')):
                        blank_cell_idx = MoveL(game_board,blank_cell_idx,num_cols)
                    elif (event.key == pygame.K_RIGHT or event.key == ord('d')):
                        blank_cell_idx = MoveR(game_board,blank_cell_idx,num_cols)        
                    elif (event.key == pygame.K_UP or event.key == ord('w')):
                        blank_cell_idx = MoveU(game_board,blank_cell_idx,num_rows,num_cols)
                    elif (event.key == pygame.K_DOWN or event.key == ord('s')):
                        blank_cell_idx = MoveD(game_board,blank_cell_idx,num_cols)
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    x,y = pygame.mouse.get_pos()
                    x_pos = x//cell_width
                    y_pos = y//cell_height
                    idx = x_pos+y_pos*num_cols
                    if idx == blank_cell_idx-1:
                        blank_cell_idx = MoveR(game_board,blank_cell_idx,num_cols)
                    elif idx == blank_cell_idx+1:
                        blank_cell_idx = MoveL(game_board,blank_cell_idx,num_cols)
                    elif idx == blank_cell_idx+num_cols:
                        blank_cell_idx = MoveU(game_board,blank_cell_idx,num_rows,num_cols)
                    elif idx == blank_cell_idx-num_cols:
                        blank_cell_idx = MoveD(game_board,blank_cell_idx,num_cols)
            if isGomeOver(game_board,size):
                game_board[blank_cell_idx] = num_cells-1
                is_running = False
            screen.fill(BACKGROUNDCOLOR)
            for i in range(num_cells):
                if game_board[i] == -1:
                    continue
                x_pos = i//num_cols
                y_pos = i%num_cols
                rect = pygame.Rect(y_pos*cell_width,x_pos*cell_height,cell_width,cell_height)
                img_area = pygame.Rect((game_board[i]%num_cols)*cell_width,(game_board[i]//num_cols)*cell_height,cell_width,cell_height)
                screen.blit(game_img_used,rect,img_area)
            for i in range(num_cols+1):
                pygame.draw.line(screen, BLACK, (i * cell_width, game_img_used_rect.height), (i * cell_width, screen.get_height()))
            for i in range(num_rows+1):
                pygame.draw.line(screen,BLACK,(0,i*cell_height),(game_img_used_rect.width,i*cell_height))
            pygame.display.update()
            clock.tick(60)
    ShowEndinterface(screen,game_img_used_rect.width,game_img_used_rect.height)
# if __name__ == '__main__':
    # main()
class MyApp(App):
        
        def main(self):
            # 创建一个窗口
            window = gui.VBox(width=300, height=200)
        
            # 创建一个文本标签
            label = gui.Label('Hello!', width=200, height=30)
            window.append(label)
        
            # 创建一个按钮
            button = gui.Button('开始拼图吧!', width=200, height=30)
            window.append(button)
        
            # 定义按钮的点击事件处理函数
            def on_button_pressed(widget):
                threading.Thread(target=pin()).start()
        
            # 绑定按钮的点击事件处理函数
            button.onclick.connect(on_button_pressed)
        
            # 返回窗口作为应用程序的主界面
            return window

    # 启动应用程序
start(MyApp)

