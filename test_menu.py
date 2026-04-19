#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Test menu system"""

import pygame
import sys

# Initialize pygame
pygame.init()
print("✓ Pygame initialized")

# Create a simple test window
width, height = 1400, 900
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("EVORULES - Menu Test")
print(f"✓ Window created: {width}x{height}")

# Test colors
BG_PRIMARY = (8, 12, 25)
TEXT_ACCENT = (0, 255, 100)
TEXT_SECONDARY = (150, 180, 220)

# Test font
font_title = pygame.font.Font(None, 48)
font_menu = pygame.font.Font(None, 24)
print("✓ Fonts loaded")

# Test menu state
selected = 0
modes = ["CLASSIC", "AI vs PLAYER", "CHAOS"]
clock = pygame.time.Clock()
running = True

print("\nMenu Test Starting...")
print("Use W/S or UP/DOWN to navigate")
print("Press ENTER to select")
print("Press Q to quit\n")

frame_count = 0
while running:
    frame_count += 1
    
    # Fill screen
    screen.fill(BG_PRIMARY)
    
    # Draw title
    title = font_title.render("EVORULES", True, TEXT_ACCENT)
    title_rect = title.get_rect(center=(width // 2, 80))
    screen.blit(title, title_rect)
    
    # Draw subtitle
    subtitle = font_menu.render("AI-Driven Evolving Maze", True, TEXT_SECONDARY)
    subtitle_rect = subtitle.get_rect(center=(width // 2, 140))
    screen.blit(subtitle, subtitle_rect)
    
    # Draw menu header
    header = font_menu.render("SELECT GAME MODE", True, TEXT_SECONDARY)
    header_rect = header.get_rect(center=(width // 2, 220))
    screen.blit(header, header_rect)
    
    # Draw modes
    for i, mode in enumerate(modes):
        y = 300 + i * 80
        color = TEXT_ACCENT if i == selected else TEXT_SECONDARY
        prefix = "► " if i == selected else "  "
        text = font_menu.render(prefix + mode, True, color)
        text_rect = text.get_rect(center=(width // 2, y))
        screen.blit(text, text_rect)
    
    # Draw instructions
    instructions = font_menu.render("Use ↑/↓ or W/S to select, ENTER to start, Q to quit", True, TEXT_SECONDARY)
    instructions_rect = instructions.get_rect(center=(width // 2, height - 100))
    screen.blit(instructions, instructions_rect)
    
    # Update display
    pygame.display.flip()
    
    # Frame rate
    clock.tick(60)
    
    # Print frame info
    if frame_count % 60 == 0:
        print(f"Frame {frame_count}: Selected = {selected} ({modes[selected]})")
    
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            print("\nWindow closed")
            running = False
        
        elif event.type == pygame.KEYDOWN:
            print(f"Key pressed: {pygame.key.name(event.key)}")
            
            if event.key in [pygame.K_w, pygame.K_UP]:
                selected = (selected - 1) % len(modes)
                print(f"  → Up! Selected: {selected} ({modes[selected]})")
            
            elif event.key in [pygame.K_s, pygame.K_DOWN]:
                selected = (selected + 1) % len(modes)
                print(f"  → Down! Selected: {selected} ({modes[selected]})")
            
            elif event.key == pygame.K_RETURN:
                print(f"  → Enter pressed! Selected mode: {modes[selected]}")
                running = False
            
            elif event.key == pygame.K_q:
                print("  → Q pressed, quitting")
                running = False

pygame.quit()
print("\nMenu test ended. Pygame closed.")
