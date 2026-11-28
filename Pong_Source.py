#-------------------------------------------------------------
# Αυτό είναι το πρώτο μου παιχνίδι σε Python.
# Είναι pong για δύο παίκτες.
#-------------------------------------------------------------
import pygame
# import random

class Player1(pygame.sprite.Sprite):                                                                      # Κλάση Player1 
    def __init__(self, all_sprites, all_players):                                                         # Το δεύτερο arg είναι το sprite group
        super().__init__(all_sprites, all_players)                                                        # Αρχικοποίηση μητρικής κλάσης
        self.image = pygame.image.load('Player1/player1.png').convert_alpha()                             # Surface Player1
        self.rect = self.image.get_frect(midleft=(0, screen_height/2))                                    # Rectangle Player1
        self.direction = pygame.math.Vector2(0,0)                                                         # Αρχικοποίηση κατεύθυνσης με [0,0]
        self.speed = 200                                                                                  # Αρχικοποίηση ταχύτητας
        self.score = 0                                                                                    # Αρχικοποίηση σκορ Player1

    def update(self, dt):
        keys = pygame.key.get_pressed()                                                                   # Είσοδος πλήκτρων
        self.direction.y = int(keys[pygame.K_s] - keys[pygame.K_w])                                       # Αλλαγή κατεύθηνσης ανάλογα με την είσοδο
        # self.direction.normalize() if self.direction else self.direction                                # Αν είχα κίνηση σε 2D κρατάει σταθερή ταχήτητα
        if self.rect.top <= 0: self.rect.top = 0                                                          # Έλεγχος αν αγγίζει τα όρια
        if self.rect.bottom >= screen_height: self.rect.bottom = screen_height
        self.rect.center += self.direction*self.speed*dt                                                  # Αλλαγή θέσης

class Player2(pygame.sprite.Sprite):                                                                      # Κλάση Player2
    def __init__(self, all_sprites, all_players):                                                         # Το δεύτερο arg είναι το sprite group
        super().__init__(all_sprites, all_players)                                                        # Αρχικοποίηση μητρικής κλάσης
        self.image = pygame.image.load('Player2/player2.png').convert_alpha() # Surface Player2
        self.rect = self.image.get_frect(midright=(screen_width, screen_height/2))                        # Rectangle Player2
        self.direction = pygame.math.Vector2()                                                            # Αρχικοποίηση κατεύθυνσης με [0,0]
        self.speed = 200                                                                                  # Αρχικοποίηση ταχύτητας
        self.score = 0                                                                                    # Αρχικοποίηση σκορ Player2
        
    def update(self, dt):
        keys = pygame.key.get_pressed()                                                                   # Είσοδος πλήκτρων
        self.direction.y = int(keys[pygame.K_DOWN] - keys[pygame.K_UP])                                   # Αλλαγή κατεύθηνσης ανάλογα με την είσοδο
        # self.direction.normalize() if self.direction else self.direction                                # Αν είχα κίνηση σε 2D κρατάει σταθερή ταχήτητα
        if self.rect.top <= 0: self.rect.top = 0                                                          # Έλεγχος αν αγγίζει τα όρια
        if self.rect.bottom >= screen_height: self.rect.bottom = screen_height
        self.rect.center += self.direction*self.speed*dt                                                  # Αλλαγή θέσης

class ScoreManager:                                                                                       # Κλάση Score
    def __init__(self):                                                                           
        self.font = pygame.font.SysFont('Bahnschrift', 30)                                                # Ορισμός γραμματοσειράς
        self.text_color = (255, 255, 255)                                                                 # Χρώμα κειμένου (λευκό)

    def score_render(self, player_score):                                                                 # Μέθοδος που ενημερώνει το σκορ
        self.text = self.font.render(str(player_score), True, self.text_color)                            # Δημιουργία επιφάνειας κειμένου με το σκορ του παίκτη
        return self.text                                                                                  # Επιστροφή της επιφάνειας κειμένου

class Ball(pygame.sprite.Sprite):                                                                         # Κλάση μπάλας
    def __init__(self, all_sprites):                                                                      # Το δεύτερο arg είναι το sprite group
        super().__init__(all_sprites)                                                                     # Αρχικοποίηση μητρικής κλάσης
        self.image = pygame.image.load('Ball/ball1.png').convert_alpha()                                  # Surface μπάλας
        self.rect = self.image.get_frect(center=(screen_width/2, screen_height/2))                        # Rectangle μπάλας
        self.direction = pygame.math.Vector2(1,-1)                                                        # Αρχικοποίηση κατεύθυνσης με [1,-1]
        self.speed = 250                                                                                  # Αρχικοποίηση ταχύτητας
        # cooldown
        self.collided = False                                                                             # Αρχικοποίηση για να μπει στο if
        self.collision_time = 0                                                                           # Αρχικοποίηση collision_time
        self.cooldown_duration = 1000                                                                     # Διάρκεια cooldown
        # initiation flag
        self.initiated = False                                                                            # Σημαία: δείχνει αν ο χρήστης έχει πατήσει Space για να ρίξει την μπάλα

    def collision_timer(self):                                                                            # Μέθοδος που δέχεται τον τωρινό χρόνο
        if self.collided:
            current_time = pygame.time.get_ticks()
            if current_time >= self.collision_time + self.cooldown_duration: self.collided = False        # Αν έχει περάσει το cooldown ορίζει ξανά το collided = False

    def update(self, dt):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]: self.initiated = True
        if self.initiated:
            self.collision_timer()                                                                            # Καλεί τη μέθοδο collision_timer
            if bool(pygame.sprite.spritecollide(ball, all_players, False)) and not self.collided:             # Έλεγχος γιά σύγκρουση μπάλας με παίχτη
                self.direction.x *= -1                                                                        # Αλλαγή κατεύθυνσης σε περίπτωση σύγκρουσης
                self.collided = True                                                                          # Έγινε η σύγκρουση
                self.collision_time = pygame.time.get_ticks()                                                 # Δέχεται την χρονική στιγμή της σύγκρουσης
            if self.rect.left <= 0:                                                                           # Αν ακουμπάει στο αριστερό άκρο
                player2.score += 1                                                                            # Άυξηση σκορ Player2
                self.rect.center = (screen_width/2,screen_height/2)                                           # Τοποθετεί την μπάλα στο κέντρο
                self.direction.x = -1                                                                         # Αλλαγή κατεύθυνσης
                self.initiated = False
            if self.rect.right >= screen_width:                                                               # Όμοια με τα παραπάνω
                player1.score += 1                                                                            # Άυξηση score Player1
                self.rect.center = (screen_width/2,screen_height/2)                                           # Τοποθετεί την μπάλα στο κέντρο
                self.direction.x = 1
                self.initiated = False
            if self.rect.bottom <= 0:                                                                         # Όμοια με τα παραπάνω
                self.rect.bottom = 0
                self.direction.y *= -1
            if self.rect.top >= screen_height:                                                                # Όμοια με τα παραπάνω
                self.rect.top = screen_height
                self.direction.y *= -1
            self.rect.center += self.direction * self.speed * dt                                              # Αλλαγή θέσης

pygame.init()                                                                                           # Αρχικοποιούμε το Pygame
screen_width, screen_height = 960, 720                                                                  # Πλάτος και ύψος παραθύρου
display_surface = pygame.display.set_mode((screen_width, screen_height))                                # Μέγεθος παραθύρου
pygame.display.set_caption('Pong')                                                                      # Τίτλος παραθύρου
pygame.display.set_icon(pygame.image.load('Image/pong.png'))          # Εικονίδιο παραθύρου
background_image = pygame.image.load('Background/background.png').convert() # Background
clock = pygame.time.Clock()                                                                             # fps

all_sprites = pygame.sprite.Group()                # Δημιουργία sprite group για όλα τα sprites
all_players = pygame.sprite.Group()                # Δημιουργία sprite group για παίχτες
player1 = Player1(all_sprites,all_players)         # Instance της κλάσης του player1
player2 = Player2(all_sprites,all_players)         # Instance της κλάσης του player2
ball = Ball(all_sprites)                           # Instance της κλάσης της μπάλας
score_manager = ScoreManager()                     # Instance της κλάσης του σκορ

# n = random.randint(1, 2)    # Τυχαία επιλογή κατεύθυνσης της μπάλας
# not_hit = True              # Αρχικά η μπάλα δεν έχει χτυπήσει κάποιον παίκτη
counter = 0
running = True                           # Σημαία για τον κύκλο του παιχνιδιού
while running:                           # Κύκλος του παιχνιδιού
    counter += 1
    dt = clock.tick()/1000               # Delta Time
    for event in pygame.event.get():     # Γεγονότα
        if event.type == pygame.QUIT:    # Τερματισμός παραθύρου
            running = False
 
    all_sprites.update(dt)                                # update

    display_surface.blit(background_image, (0,0))         # Εμφάνιση background
    all_sprites.draw(display_surface)                     # Εμφάνιση των sprites
    score1 = score_manager.score_render(player1.score)    # Ενημέρωση σκορ Player1
    score2 = score_manager.score_render(player2.score)    # Ενημέρωση σκορ Player2
    display_surface.blit(score1, (screen_width/2-50, 10)) # Εμφάνιση σκορ Player1
    display_surface.blit(score2, (screen_width/2+30, 10)) # Εμφάνιση σκορ Player2
    # Winner check
    if player1.score == 10:
        print("Player1 (RED) won!")
        running = False
    if player2.score == 10:
        print("Player2 (BLUE) won!")
        running = False
    pygame.display.update()                               # Επικαιροποίηση της οθόνης

pygame.quit()
print(f'{counter} επαναλήψεις συνολικά.')

'''
if not_hit:
    n = randint(1, 2)
    ball_x_pos += (-1) ** n
else:
    Ό,τι κώδικα χρειάζεται για να αλλάξει η κατεύθυνση της μπάλας όταν χτυπήσει τον παίκτη
'''
# !!! Να προσθεσω οταν μπει γκολ να οριζεται not_hit = True και το n=1 ή n=2 αναλογα με τον νικητη !!!
# Να δω αν μπορώ να χρησιμοποιήσω inheritance για players  με μια μητρικη κλαση "Player()"
# Να κάνω normalize() τη κατεύθυνση της μπάλας; - Μάλλον όχι...
# (Να προσθέσω όριο για να μην βγαίνουν οι παίχτες έξω από την οθόνη.) try one liner!
# Μπορώ να κάνω troll pong που θα πρέπει να αποφύγεις την μπάλα, γιατί θα διαγράφεται η ρακέτα.
# Μπορώ να κάνω μενού με pong variants.