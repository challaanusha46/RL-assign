import pygame
import time

# Define colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

# Define grid size
WIDTH = 20
HEIGHT = 20
MARGIN = 5

# Dummy data for UAV and bird states in XY-plane and XZ-plane
UAV_state_XY = [(5, 5), (6, 5), (7, 5), (8, 5)]
UAV_state_XZ = [(5, 1), (6, 2), (7, 3), (8, 4)]

Bird_state_XY = [[(3, 3), (4, 4)], [(4, 3), (5, 4)], [(5, 3), (6, 4)], [(6, 3), (7, 4)]]
Bird_state_XZ = [[(3, 1), (4, 1)], [(4, 2), (5, 2)], [(5, 3), (6, 3)], [(6, 4), (7, 4)]]

# Initialize Pygame
pygame.init()

# Set the size of the window for dual views
window_width = (WIDTH + MARGIN) * 20 + MARGIN
window_height = (HEIGHT + MARGIN) * 20 + MARGIN
WINDOW_SIZE = [window_width * 2 + 50, window_height]  # Additional space for separation
screen = pygame.display.set_mode(WINDOW_SIZE)
pygame.display.set_caption("UAV and Birds in XY and XZ Planes")

def draw_grid(current_time_step, plane):
    base_x = 0 if plane == 'XY' else window_width + 50  # Offset for the second grid
    uav_state = UAV_state_XY if plane == 'XY' else UAV_state_XZ
    bird_state = Bird_state_XY if plane == 'XY' else Bird_state_XZ

    for row in range(20):
        for column in range(20):
            color = GRAY
            if (row, column) in bird_state[current_time_step]:
                color = RED
            if (row, column) == uav_state[current_time_step]:
                color = GREEN
            pygame.draw.rect(screen, color, [base_x + (MARGIN + WIDTH) * column + MARGIN,
                                             (MARGIN + HEIGHT) * row + MARGIN,
                                             WIDTH,
                                             HEIGHT])

# Run the game loop
done = False
current_time_step = 0

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    screen.fill(WHITE)  # Clear the screen

    # Draw both grids
    draw_grid(current_time_step, 'XY')
    draw_grid(current_time_step, 'XZ')

    current_time_step += 1
    if current_time_step >= len(UAV_state_XY):
        current_time_step = 0

    pygame.display.flip()
    time.sleep(1)

pygame.quit()