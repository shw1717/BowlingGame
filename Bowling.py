import flet as ft
import random

# 점수 계산 클래스
class BowlingGame:
    def __init__(self):
        self.rolls = []

    def roll(self, pins):
        self.rolls.append(pins)

    def is_strike(self, index):
        return self.rolls[index] == 10
    
    def is_spare(self, index):
        return self.rolls[index] + self.rolls[index + 1] == 10
    
    def strike_score(self, index):
        return 10 + self.rolls[index + 1] + self.rolls[index + 2]
    
    def spare_score(self, index):
        return 10 + self.rolls[index + 2]
    
    def frame_score(self, index):
        return self.rolls[index] + self.rolls[index + 1]

    def score(self):
        scores = []
        score = 0
        index = 0

        for frame in range(10):
            if self.is_strike(index):
                score += self.strike_score(index)
                index += 1
            elif self.is_spare(index):
                score += self.spare_score(index)
                index += 2
            else:
                score += self.frame_score(index)
                index += 2

            scores.append(score)

        return scores

# Flet UI
def main(page: ft.Page):
    page.title = "볼링 게임"
    page.window_width = 600
    page.window_height = 700
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    frames_row = ft.Row(alignment=ft.MainAxisAlignment.CENTER, wrap=True, spacing=12)
    final_score = ft.Text("", size=22, weight="bold")

    def create_frame_box(top_text, score):
        return ft.Container(
            content=ft.Column(
                [
                    ft.Container(
                        content=ft.Text(top_text, size=20, weight="bold", color="black"),
                        height=40,
                        alignment=ft.Alignment(0, 0),
                        border=ft.border.only(bottom=ft.border.BorderSide(2, "black"))
                    ),

                
                    ft.Container(
                        content=ft.Text(str(score), size=18, weight="bold", color="blue"),
                        height=40,
                        alignment=ft.Alignment(0, 0)
                    )
                ],
                spacing=0
            ),
            width=65,
            height=85,
            border=ft.border.all(2, "black"),
            border_radius=8,
            bgcolor="#F9F9F9",
            padding=2
        )
    
    def play_game(e):
        game = BowlingGame()

        # 게임 진행 (랜덤)
        for frame in range(1, 11):
            if frame < 10:
                first = random.randint(0, 10)
                game.roll(first)

                if first != 10:
                    second = random.randint(0, 10 - first)
                    game.roll(second)

            else:
                first = random.randint(0, 10)
                game.roll(first)

                second = random.randint(0, 10 if first == 10 else 10 - first)
                game.roll(second)

                if first == 10 or first + second == 10:
                    third = random.randint(0, 10)
                    game.roll(third)

        # 결과 출력 생성
        rolls = game.rolls
        scores = game.score()

        frames_row.controls.clear()

        index = 0

        for frame in range(10):
            if frame == 9:
                remaining = rolls[index:]
                text = " ".join(
                    "X" if r == 10 else str(r) for r in remaining
                )

            elif index < len(rolls) and rolls[index] == 10:
                text = "X"
                index  += 1

            elif index + 1 < len(rolls):
                if rolls[index] + rolls[index + 1] == 10:
                    text = f"{rolls[index]} /"
                else:
                    text = f"{rolls[index]} {rolls[index + 1]}"
                index += 2

            else:
                text = str(rolls[index]) if index < len(rolls) else "-"

            frames_row.controls.append(
                create_frame_box(text, scores[frame])
            )

        final_score.value = f"최종 점수: {scores[-1]}"
        page.update()

    page.add(
        ft.Column(
            [
                ft.Text("볼링 게임", size=30, weight="bold"),
                ft.ElevatedButton(
                    "게임 시작",
                    on_click=play_game,
                    width=200,
                    height=50
                ),
                ft.Divider(),
                frames_row,
                ft.Divider(),
                final_score
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )


ft.app(target=main)