#!/usr/bin/env python3
"""
Simple test to verify menu selection works
"""
import pygame
import sys

pygame.init()
screen = pygame.display.set_mode((1400, 900))
pygame.display.set_caption("EVORULES - Menu Test")
clock = pygame.time.Clock()

# Simple menu test
selected = 0
modes = ["CLASSIC", "AI vs PLAYER", "CHAOS"]
running = True

print("Menu Test Started - Keyboard Input Debug")
print("Controls: W/S or UP/DOWN to navigate, ENTER to select, Q to quit\n")

while running:
    screen.fill((8, 12, 25))
    
    # Draw title
    font_large = pygame.font.Font(None, 48)
    font_small = pygame.font.Font(None, 24)
    
    title = font_large.render("EVORULES", True, (0, 255, 100))
    screen.blit(title, (700 - title.get_width()//2, 80))
    
    # Draw mode options
    for i, mode in enumerate(modes):
        y = 300 + i * 80
        color = (0, 255, 100) if i == selected else (100, 150, 200)
        prefix = "► " if i == selected else "  "
        
        text = font_small.render(prefix + mode, True, color)
        screen.blit(text, (700 - text.get_width()//2, y))
    
    # Draw instructions
    instructions = font_small.render("W/S or ↑/↓ = Navigate | ENTER = Select | Q = Quit", True, (150, 150, 150))
    screen.blit(instructions, (700 - instructions.get_width()//2, 800))
    
    pygame.display.flip()
    clock.tick(60)
    
    # Process all events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            print("[EVENT] Window closed")
        
        elif event.type == pygame.KEYDOWN:
            key_name = pygame.key.name(event.key)
            print(f"[KEYDOWN] {key_name}")
            
            if event.key in [pygame.K_w, pygame.K_UP]:
                selected = (selected - 1) % len(modes)
                print(f"  → Selection moved UP to {selected}: {modes[selected]}")
            
            elif event.key in [pygame.K_s, pygame.K_DOWN]:
                selected = (selected + 1) % len(modes)
                print(f"  → Selection moved DOWN to {selected}: {modes[selected]}")
            
            elif event.key == pygame.K_RETURN:
                print(f"[SELECTED] {modes[selected]}")
                print("Menu test complete!")
                running = False
            
            elif event.key == pygame.K_q:
                print("[QUIT] User pressed Q")
                running = False

pygame.quit()
print("\nTest ended successfully!")
