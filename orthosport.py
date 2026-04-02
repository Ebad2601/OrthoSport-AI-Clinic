"""
OrthoSport AI Clinic
====================
A sports injury triage game built by Muhammad Ebadur Rahman Siddiqui
Founder, OrthoAI | Pre-Medical Student, Karachi, Pakistan

Controls: Mouse clicks only. No keyboard needed.
Install:  pip install pygame
Run:      python orthosport.py
"""

import pygame
import sys
import math
import random
import time

pygame.init()

# ── CONSTANTS ─────────────────────────────────────────────────────────────────
W, H = 1100, 700
FPS  = 60

# Colour palette — navy / teal / coral medical theme
BG       = (10,  18,  35)
PANEL    = (18,  30,  55)
CARD     = (24,  40,  72)
ACCENT   = (0,  196, 160)   # teal
CORAL    = (230, 90,  80)
AMBER    = (255, 185,  50)
WHITE    = (240, 248, 255)
LGREY    = (130, 155, 190)
DGREY    = (55,  70,  100)
GREEN    = (60,  210, 120)
RED      = (220,  70,  70)
BLUE     = (60,  130, 230)
PURPLE   = (140, 100, 220)

# ── FONTS ─────────────────────────────────────────────────────────────────────
def font(size, bold=False):
    return pygame.font.SysFont("segoeui", size, bold=bold)

F_TITLE  = font(38, True)
F_HEAD   = font(24, True)
F_BODY   = font(18)
F_SMALL  = font(14)
F_TINY   = font(12)
F_BIG    = font(52, True)

# ── CASES DATABASE ────────────────────────────────────────────────────────────
CASES = [
    {
        "athlete": "Striker, 22 y/o",
        "sport": "Football",
        "mechanism": "Planted foot, twisted knee on tackle",
        "symptoms": ["Immediate severe pain", "Audible pop heard", "Rapid knee swelling", "Instability on weight-bearing", "Positive Lachman test"],
        "imaging_options": ["X-Ray", "MRI", "CT Scan", "Ultrasound"],
        "correct_imaging": "MRI",
        "imaging_reason": "MRI is gold standard for soft tissue — ACL, meniscus, cartilage. X-Ray rules out fracture but misses ligament tears.",
        "diagnoses": ["ACL Tear", "Medial Meniscus Tear", "Lateral Collateral Ligament Sprain", "Patellar Fracture"],
        "correct_diagnosis": "ACL Tear",
        "treatments": ["RICE + Physiotherapy", "Surgical ACL Reconstruction", "Corticosteroid Injection", "Immobilisation only"],
        "correct_treatment": "Surgical ACL Reconstruction",
        "ai_insight": "ML models trained on MRI + biomechanical data now predict ACL re-tear risk post-op with 84% accuracy, guiding return-to-sport decisions.",
        "severity": "HIGH",
        "sport_color": (20, 160, 80),
        "icon": "⚽"
    },
    {
        "athlete": "Bowler, 19 y/o",
        "sport": "Cricket",
        "mechanism": "Repetitive overhead bowling — 400 overs/season",
        "symptoms": ["Gradual lower back pain", "Pain radiating to buttock", "Worse with extension", "No trauma", "Young athlete"],
        "imaging_options": ["X-Ray", "MRI", "CT Scan", "Ultrasound"],
        "correct_imaging": "CT Scan",
        "imaging_reason": "CT Scan best defines bony defect in spondylolysis. MRI detects early stress reaction; both valid but CT is definitive for the cortical fracture.",
        "diagnoses": ["Lumbar Spondylolysis", "Lumbar Disc Herniation", "Sacroiliac Joint Dysfunction", "Muscle Strain"],
        "correct_diagnosis": "Lumbar Spondylolysis",
        "treatments": ["Rest + Bracing + Physiotherapy", "Surgery immediately", "Corticosteroid injection", "Continue bowling with pain management"],
        "correct_treatment": "Rest + Bracing + Physiotherapy",
        "ai_insight": "AI motion analysis of bowling action can identify high-risk biomechanical patterns — side-on vs mixed technique — before pain develops, enabling early intervention.",
        "severity": "MEDIUM",
        "sport_color": (200, 150, 50),
        "icon": "🏏"
    },
    {
        "athlete": "Sprinter, 25 y/o",
        "sport": "Athletics",
        "mechanism": "Sudden hamstring strain at 40m — felt like being shot",
        "symptoms": ["Sharp posterior thigh pain", "Immediate collapse", "Palpable defect in hamstring", "Bruising appearing", "Cannot sprint"],
        "imaging_options": ["X-Ray", "MRI", "CT Scan", "Ultrasound"],
        "correct_imaging": "MRI",
        "imaging_reason": "MRI provides precise grading of hamstring tears (Grade I-III) and identifies proximal avulsion — critical for surgical vs. conservative decision.",
        "diagnoses": ["Grade III Proximal Hamstring Avulsion", "Grade I Hamstring Strain", "Sciatic Nerve Injury", "Femoral Stress Fracture"],
        "correct_diagnosis": "Grade III Proximal Hamstring Avulsion",
        "treatments": ["Surgical Reattachment", "RICE Protocol only", "Corticosteroid Injection", "Immediate Return to Sport"],
        "correct_treatment": "Surgical Reattachment",
        "ai_insight": "Wearable GPS + IMU data in elite sprinters can flag asymmetric hamstring loading in training weeks before clinical injury — ML models reach 78% predictive accuracy.",
        "severity": "HIGH",
        "sport_color": (220, 80, 40),
        "icon": "🏃"
    },
    {
        "athlete": "Table Tennis Player, 17 y/o",
        "sport": "Table Tennis",
        "mechanism": "Repetitive wrist snap strokes — 6 hrs/day training",
        "symptoms": ["Ulnar-sided wrist pain", "Clicking on rotation", "Pain gripping paddle", "Worse after play", "No single injury"],
        "imaging_options": ["X-Ray", "MRI", "CT Scan", "Ultrasound"],
        "correct_imaging": "MRI",
        "imaging_reason": "MRI with or without arthrogram best evaluates TFCC tears — the fibrocartilage complex on the ulnar wrist, commonly injured in racket sports.",
        "diagnoses": ["TFCC Tear", "De Quervain's Tenosynovitis", "Scaphoid Fracture", "Carpal Tunnel Syndrome"],
        "correct_diagnosis": "TFCC Tear",
        "treatments": ["Wrist Splinting + Load Reduction + Physio", "Immediate Wrist Arthroscopy", "Cortisone Injection only", "Ignore and continue training"],
        "correct_treatment": "Wrist Splinting + Load Reduction + Physio",
        "ai_insight": "AI analysis of paddle velocity and wrist kinematics using high-speed cameras can quantify TFCC loading per stroke — informing technique modification before injury.",
        "severity": "MEDIUM",
        "sport_color": (80, 160, 220),
        "icon": "🏓"
    },
    {
        "athlete": "Goalkeeper, 28 y/o",
        "sport": "Football",
        "mechanism": "Collision — direct blow to lateral knee from opponent",
        "symptoms": ["Lateral knee pain", "Varus stress test positive", "Lateral joint line tenderness", "Mild swelling", "No instability walking"],
        "imaging_options": ["X-Ray", "MRI", "CT Scan", "Ultrasound"],
        "correct_imaging": "MRI",
        "imaging_reason": "MRI evaluates LCL integrity and rules out concurrent injury to posterolateral corner, popliteus tendon, and fibular head — often co-injured.",
        "diagnoses": ["Lateral Collateral Ligament Sprain", "Fibular Head Fracture", "ACL Tear", "IT Band Syndrome"],
        "correct_diagnosis": "Lateral Collateral Ligament Sprain",
        "treatments": ["RICE + Bracing + Gradual Physiotherapy", "Immediate Surgery", "Corticosteroid Injection", "Arthroscopy"],
        "correct_treatment": "RICE + Bracing + Gradual Physiotherapy",
        "ai_insight": "ML models using video analysis of goalkeeper diving mechanics identify asymmetric lateral knee loading — associated with increased LCL stress per landing.",
        "severity": "MEDIUM",
        "sport_color": (20, 160, 80),
        "icon": "🥅"
    },
    {
        "athlete": "Swimmer, 16 y/o",
        "sport": "Swimming",
        "mechanism": "Freestyle — shoulder impingement over 3-month season",
        "symptoms": ["Anterior shoulder pain", "Painful arc 60–120°", "Pain with internal rotation", "Hawkins-Kennedy test positive", "No instability"],
        "imaging_options": ["X-Ray", "MRI", "CT Scan", "Ultrasound"],
        "correct_imaging": "Ultrasound",
        "imaging_reason": "Dynamic ultrasound is ideal for rotator cuff impingement — shows real-time subacromial impingement during movement and assesses cuff integrity. Cost-effective in young athletes.",
        "diagnoses": ["Subacromial Impingement Syndrome", "Rotator Cuff Tear", "AC Joint Injury", "Shoulder Instability"],
        "correct_diagnosis": "Subacromial Impingement Syndrome",
        "treatments": ["Physiotherapy + Stroke Technique Correction", "Surgical Decompression", "Corticosteroid Injection only", "Complete rest for 6 months"],
        "correct_treatment": "Physiotherapy + Stroke Technique Correction",
        "ai_insight": "AI-powered underwater motion capture in swimming pools analyses stroke mechanics in real time — detecting high shoulder impingement load patterns invisible to poolside coaches.",
        "severity": "LOW",
        "sport_color": (40, 120, 200),
        "icon": "🏊"
    },
    {
        "athlete": "Long Distance Runner, 30 y/o",
        "sport": "Athletics",
        "mechanism": "Increased training load — 120 km/week. Gradual onset shin pain",
        "symptoms": ["Medial tibial pain on exertion", "Worse during run, eases with rest", "Point tenderness along tibia", "No fracture line on X-Ray", "Training load spike last month"],
        "imaging_options": ["X-Ray", "MRI", "CT Scan", "Ultrasound"],
        "correct_imaging": "MRI",
        "imaging_reason": "MRI detects periosteal oedema and early stress reaction before X-Ray changes appear. Identifies high-risk 'dreaded black line' complete fractures that require immediate non-weight-bearing.",
        "diagnoses": ["Tibial Stress Fracture", "Shin Splints (MTSS)", "Compartment Syndrome", "Deep Vein Thrombosis"],
        "correct_diagnosis": "Tibial Stress Fracture",
        "treatments": ["Immediate Rest + Non-Weight-Bearing + Load Monitoring", "Continue running with pain management", "Surgery immediately", "Compression bandaging only"],
        "correct_treatment": "Immediate Rest + Non-Weight-Bearing + Load Monitoring",
        "ai_insight": "ML models combining GPS training load data, bone density scans, and biomechanical gait features predict tibial stress fracture risk in runners with AUC 0.82 — enabling early load reduction.",
        "severity": "HIGH",
        "sport_color": (220, 80, 40),
        "icon": "🏅"
    },
    {
        "athlete": "Basketball Player, 21 y/o",
        "sport": "Basketball",
        "mechanism": "Landing awkwardly after jump — ankle rolled inward",
        "symptoms": ["Lateral ankle pain", "Rapid swelling", "ATFL tenderness", "Ottawa rules: no bony tenderness", "Weight-bearing possible with pain"],
        "imaging_options": ["X-Ray", "MRI", "CT Scan", "Ultrasound"],
        "correct_imaging": "X-Ray",
        "imaging_reason": "Ottawa Ankle Rules guide clinical imaging decisions. No bony tenderness at key points and ability to weight-bear means X-Ray is sufficient to rule out fracture. MRI not required acutely.",
        "diagnoses": ["Lateral Ankle Ligament Sprain (Grade II)", "Lateral Malleolus Fracture", "Peroneal Tendon Tear", "Achilles Tendon Rupture"],
        "correct_diagnosis": "Lateral Ankle Ligament Sprain (Grade II)",
        "treatments": ["RICE + Ankle Taping + Proprioceptive Rehabilitation", "Surgical repair immediately", "Immobilisation in cast for 6 weeks", "Ignore — play through it"],
        "correct_treatment": "RICE + Ankle Taping + Proprioceptive Rehabilitation",
        "ai_insight": "AI analysis of landing mechanics using markerless motion capture identifies high ankle valgus loads in real-time during training — a key modifiable risk factor for lateral ankle sprains.",
        "severity": "LOW",
        "sport_color": (220, 120, 20),
        "icon": "🏀"
    },
]

# ── HELPER FUNCTIONS ──────────────────────────────────────────────────────────
def draw_rounded_rect(surf, color, rect, radius=12, alpha=None):
    if alpha is not None:
        s = pygame.Surface((rect[2], rect[3]), pygame.SRCALPHA)
        pygame.draw.rect(s, (*color, alpha), (0, 0, rect[2], rect[3]), border_radius=radius)
        surf.blit(s, (rect[0], rect[1]))
    else:
        pygame.draw.rect(surf, color, rect, border_radius=radius)

def draw_text(surf, text, font_obj, color, x, y, align="left", max_width=None):
    if max_width:
        words = text.split()
        lines, line = [], []
        for w in words:
            test = " ".join(line + [w])
            if font_obj.size(test)[0] <= max_width:
                line.append(w)
            else:
                if line:
                    lines.append(" ".join(line))
                line = [w]
        if line:
            lines.append(" ".join(line))
        for i, l in enumerate(lines):
            draw_text(surf, l, font_obj, color, x, y + i * (font_obj.get_height() + 3), align)
        return len(lines) * (font_obj.get_height() + 3)
    else:
        surf_t = font_obj.render(text, True, color)
        rx = x - (surf_t.get_width() if align == "right" else surf_t.get_width()//2 if align == "center" else 0)
        surf.blit(surf_t, (rx, y))
        return surf_t.get_height()

def lerp_color(c1, c2, t):
    return tuple(int(c1[i] + (c2[i]-c1[i])*t) for i in range(3))

def pulse(t, speed=2):
    return 0.5 + 0.5*math.sin(t*speed)

# ── BUTTON CLASS ──────────────────────────────────────────────────────────────
class Button:
    def __init__(self, rect, text, color=ACCENT, text_color=BG, radius=10, font_obj=None, border_color=None):
        self.rect = pygame.Rect(rect)
        self.text = text
        self.color = color
        self.text_color = text_color
        self.radius = radius
        self.font = font_obj or F_BODY
        self.hover = False
        self.border_color = border_color
        self.selected = False

    def draw(self, surf, t=0):
        col = self.color
        if self.selected:
            col = ACCENT
        elif self.hover:
            col = lerp_color(self.color, WHITE, 0.15)
        draw_rounded_rect(surf, col, self.rect, self.radius)
        if self.border_color or self.selected:
            bc = ACCENT if self.selected else self.border_color
            pygame.draw.rect(surf, bc, self.rect, 2, border_radius=self.radius)
        text_surf = self.font.render(self.text, True, WHITE if self.selected else self.text_color)
        tx = self.rect.centerx - text_surf.get_width()//2
        ty = self.rect.centery - text_surf.get_height()//2
        surf.blit(text_surf, (tx, ty))

    def check(self, pos):
        self.hover = self.rect.collidepoint(pos)
        return self.hover

    def click(self, pos):
        return self.rect.collidepoint(pos)

# ── GAME CLASS ────────────────────────────────────────────────────────────────
class OrthoSportGame:
    def __init__(self):
        self.screen = pygame.display.set_mode((W, H))
        pygame.display.set_caption("OrthoSport AI Clinic — Muhammad Ebadur Rahman Siddiqui")
        self.clock = pygame.time.Clock()
        self.t = 0.0

        self.state = "menu"    # menu / game / result / gameover / credits
        self.cases = random.sample(CASES, len(CASES))
        self.case_idx = 0
        self.score = 0
        self.total_cases = len(CASES)
        self.phase = "imaging" # imaging / diagnosis / treatment / insight
        self.selected = None
        self.feedback = None
        self.feedback_timer = 0
        self.time_limit = 30.0
        self.time_left = self.time_limit
        self.case_start = time.time()
        self.case_scores = []
        self.streak = 0
        self.max_streak = 0
        self.particles = []
        self.phase_correct = {"imaging": None, "diagnosis": None, "treatment": None}
        self.buttons = []

    def current_case(self):
        return self.cases[self.case_idx]

    def spawn_particles(self, x, y, color, n=12):
        for _ in range(n):
            angle = random.uniform(0, 2*math.pi)
            speed = random.uniform(2, 6)
            self.particles.append({
                "x": x, "y": y,
                "vx": math.cos(angle)*speed,
                "vy": math.sin(angle)*speed,
                "life": 1.0,
                "color": color,
                "size": random.randint(3, 8)
            })

    def update_particles(self):
        for p in self.particles:
            p["x"] += p["vx"]
            p["y"] += p["vy"]
            p["vy"] += 0.15
            p["life"] -= 0.025
        self.particles = [p for p in self.particles if p["life"] > 0]

    def draw_particles(self):
        for p in self.particles:
            alpha = int(p["life"] * 255)
            r = max(1, int(p["size"] * p["life"]))
            s = pygame.Surface((r*2, r*2), pygame.SRCALPHA)
            pygame.draw.circle(s, (*p["color"], alpha), (r, r), r)
            self.screen.blit(s, (int(p["x"])-r, int(p["y"])-r))

    # ── DRAW BACKGROUND ───────────────────────────────────────────────────────
    def draw_bg(self):
        self.screen.fill(BG)
        # subtle grid
        for x in range(0, W, 60):
            pygame.draw.line(self.screen, (20, 32, 58), (x, 0), (x, H))
        for y in range(0, H, 60):
            pygame.draw.line(self.screen, (20, 32, 58), (0, y), (W, y))
        # top bar
        draw_rounded_rect(self.screen, PANEL, (0, 0, W, 58), 0)
        pygame.draw.line(self.screen, ACCENT, (0, 58), (W, 58), 1)

    # ── DRAW TOP BAR ──────────────────────────────────────────────────────────
    def draw_topbar(self):
        draw_text(self.screen, "OrthoSport AI Clinic", F_HEAD, ACCENT, 16, 14)
        draw_text(self.screen, "by Muhammad Ebadur Rahman Siddiqui · OrthoAI", F_TINY, LGREY, 16, 38)
        # score
        score_text = f"Score: {self.score}"
        draw_text(self.screen, score_text, F_HEAD, WHITE, W//2, 16, align="center")
        # case progress
        prog = f"Case {self.case_idx+1} of {self.total_cases}"
        draw_text(self.screen, prog, F_SMALL, LGREY, W//2, 38, align="center")
        # streak
        if self.streak > 1:
            streak_col = AMBER if self.streak >= 3 else GREEN
            draw_text(self.screen, f"🔥 {self.streak} streak", F_SMALL, streak_col, W-20, 14, align="right")
        # timer
        if self.state == "game":
            elapsed = time.time() - self.case_start
            self.time_left = max(0, self.time_limit - elapsed)
            pct = self.time_left / self.time_limit
            bar_w = 200
            bar_x = W - bar_w - 20
            bar_y = 36
            draw_rounded_rect(self.screen, DGREY, (bar_x, bar_y, bar_w, 10), 5)
            col = GREEN if pct > 0.5 else AMBER if pct > 0.25 else CORAL
            draw_rounded_rect(self.screen, col, (bar_x, bar_y, int(bar_w*pct), 10), 5)
            draw_text(self.screen, f"{self.time_left:.0f}s", F_TINY, LGREY, bar_x-4, bar_y-1, align="right")

    # ── MENU SCREEN ───────────────────────────────────────────────────────────
    def draw_menu(self):
        self.draw_bg()
        draw_rounded_rect(self.screen, PANEL, (W//2-320, 80, 640, 540), 20)
        pygame.draw.rect(self.screen, ACCENT, (W//2-320, 80, 640, 540), 2, border_radius=20)

        # animated pulse ring
        r = int(60 + 8*pulse(self.t, 1.5))
        s = pygame.Surface((r*2, r*2), pygame.SRCALPHA)
        pygame.draw.circle(s, (*ACCENT, 40), (r, r), r)
        self.screen.blit(s, (W//2-r, 148-r+60))

        draw_text(self.screen, "⚕", F_BIG, ACCENT, W//2, 150, align="center")
        draw_text(self.screen, "OrthoSport AI Clinic", F_TITLE, WHITE, W//2, 240, align="center")
        draw_text(self.screen, "Sports Injury Triage Simulator", F_BODY, LGREY, W//2, 285, align="center")

        # feature pills
        features = [("🔬 Real Clinical Cases", ACCENT), ("🤖 AI Insights", PURPLE), ("⏱ Timed Rounds", AMBER)]
        px = W//2 - 280
        for txt, col in features:
            tw = F_SMALL.size(txt)[0] + 20
            draw_rounded_rect(self.screen, col, (px, 320, tw, 28), 14, alpha=40)
            pygame.draw.rect(self.screen, col, (px, 320, tw, 28), 1, border_radius=14)
            draw_text(self.screen, txt, F_SMALL, col, px+tw//2, 325, align="center")
            px += tw + 10

        info_lines = [
            "You are an AI-assisted orthopaedic doctor at a sports clinic.",
            "For each injured athlete: choose the right imaging → diagnosis → treatment.",
            "8 cases · 30 seconds each · Score based on accuracy + speed"
        ]
        for i, line in enumerate(info_lines):
            draw_text(self.screen, line, F_SMALL, LGREY, W//2, 375 + i*22, align="center")

        self.start_btn = Button((W//2-100, 470, 200, 48), "▶  START GAME", ACCENT, BG, 12, F_HEAD)
        self.credits_btn = Button((W//2-60, 530, 120, 34), "Credits", CARD, LGREY, 8, F_SMALL, DGREY)
        self.start_btn.draw(self.screen)
        self.credits_btn.draw(self.screen)

        draw_text(self.screen, f"Built with Python · Pygame · Sports Medicine & AI Research", F_TINY, DGREY, W//2, 610, align="center")

    # ── CREDITS SCREEN ────────────────────────────────────────────────────────
    def draw_credits(self):
        self.draw_bg()
        draw_rounded_rect(self.screen, PANEL, (W//2-340, 80, 680, 520), 20)
        pygame.draw.rect(self.screen, ACCENT, (W//2-340, 80, 680, 520), 2, border_radius=20)
        draw_text(self.screen, "About This Game", F_TITLE, WHITE, W//2, 100, align="center")
        draw_text(self.screen, "━━━━━━━━━━━━━━━━━━━━━━━━", F_SMALL, ACCENT, W//2, 132, align="center")

        lines = [
            ("Creator", "Muhammad Ebadur Rahman Siddiqui", WHITE),
            ("Role", "Pre-Medical Student · Founder, OrthoAI", LGREY),
            ("Location", "Karachi, Pakistan", LGREY),
            ("Contact", "m.ebadurrahmansiddiqui@gmail.com", ACCENT),
            ("", "", WHITE),
            ("Research", "3 Preprints on AI in Orthopaedics (Zenodo)", LGREY),
            ("DOI 1", "10.5281/zenodo.18693943", BLUE),
            ("DOI 2", "10.5281/zenodo.18612215", BLUE),
            ("DOI 3", "10.5281/zenodo.18612703", BLUE),
            ("", "", WHITE),
            ("Purpose", "Demonstrates applied knowledge of sports injury", LGREY),
            ("", "medicine, orthopaedic imaging, and AI diagnostics", LGREY),
            ("Built with", "Python 3 · Pygame · Clinical Medicine Knowledge", LGREY),
        ]
        y = 160
        for label, val, col in lines:
            if label:
                draw_text(self.screen, f"{label}:", F_SMALL, DGREY, W//2-300, y)
                draw_text(self.screen, val, F_SMALL, col, W//2-160, y)
            y += 22

        self.back_btn = Button((W//2-80, 555, 160, 38), "← Back", CARD, WHITE, 10, F_BODY, DGREY)
        self.back_btn.draw(self.screen)

    # ── GAME SCREEN ───────────────────────────────────────────────────────────
    def build_game_buttons(self):
        case = self.current_case()
        self.buttons = []
        if self.phase == "imaging":
            opts = case["imaging_options"]
        elif self.phase == "diagnosis":
            opts = case["diagnoses"]
        else:
            opts = case["treatments"]

        cols = 2
        bw, bh = 340, 52
        gap = 12
        total_w = cols*bw + (cols-1)*gap
        start_x = W//2 - total_w//2
        start_y = 440

        for i, opt in enumerate(opts):
            col = i % cols
            row = i // cols
            x = start_x + col*(bw+gap)
            y = start_y + row*(bh+gap)
            btn = Button((x, y, bw, bh), opt, CARD, WHITE, 10, F_SMALL, DGREY)
            self.buttons.append((btn, opt))

    def draw_game(self):
        self.draw_bg()
        self.draw_topbar()

        case = self.current_case()

        # ── LEFT PANEL — patient info ──────────────────────────────────────
        draw_rounded_rect(self.screen, PANEL, (14, 68, 300, 460), 14)
        pygame.draw.rect(self.screen, case["sport_color"], (14, 68, 300, 50), 0, border_radius=14)
        pygame.draw.rect(self.screen, case["sport_color"], (14, 88, 300, 30))

        draw_text(self.screen, case["icon"] + "  " + case["sport"], F_HEAD, WHITE, 26, 75)
        draw_text(self.screen, case["athlete"], F_SMALL, WHITE, 26, 101)

        y = 132
        draw_text(self.screen, "MECHANISM", F_TINY, ACCENT, 26, y); y += 16
        h = draw_text(self.screen, case["mechanism"], F_SMALL, LGREY, 26, y, max_width=270)
        y += h + 16

        draw_text(self.screen, "SYMPTOMS", F_TINY, AMBER, 26, y); y += 16
        for sym in case["symptoms"]:
            draw_rounded_rect(self.screen, DGREY, (26, y, 270, 22), 4)
            draw_text(self.screen, "• " + sym, F_TINY, WHITE, 32, y+4)
            y += 26

        # severity badge
        sev_col = RED if case["severity"] == "HIGH" else AMBER if case["severity"] == "MEDIUM" else GREEN
        draw_rounded_rect(self.screen, sev_col, (26, 490, 120, 26), 13, alpha=50)
        pygame.draw.rect(self.screen, sev_col, (26, 490, 120, 26), 1, border_radius=13)
        draw_text(self.screen, f"Severity: {case['severity']}", F_TINY, sev_col, 86, 495, align="center")

        # ── RIGHT PANEL — phase display ────────────────────────────────────
        rx, rw = 328, W - 328 - 14
        draw_rounded_rect(self.screen, PANEL, (rx, 68, rw, 60), 14)

        phases = ["1. Imaging", "2. Diagnosis", "3. Treatment"]
        phase_map = {"imaging": 0, "diagnosis": 1, "treatment": 2}
        pi = phase_map.get(self.phase, 0)
        pw = rw // 3
        for i, ph in enumerate(phases):
            px2 = rx + i*pw
            if i == pi:
                draw_rounded_rect(self.screen, ACCENT, (px2+4, 72, pw-8, 52), 10)
                draw_text(self.screen, ph, F_BODY, BG, px2+pw//2, 87, align="center")
            else:
                col_p = GREEN if i < pi else LGREY
                correct = list(self.phase_correct.values())[i]
                if correct is True: col_p = GREEN
                elif correct is False: col_p = CORAL
                draw_text(self.screen, ph, F_SMALL, col_p, px2+pw//2, 90, align="center")

        # Phase question
        phase_questions = {
            "imaging": "Which imaging modality do you order?",
            "diagnosis": "What is your primary diagnosis?",
            "treatment": "What is the most appropriate treatment?"
        }
        draw_rounded_rect(self.screen, CARD, (rx, 138, rw, 50), 10)
        q_col = ACCENT if self.phase == "imaging" else AMBER if self.phase == "diagnosis" else PURPLE
        draw_text(self.screen, phase_questions[self.phase], F_HEAD, q_col, rx + rw//2, 153, align="center")

        # Feedback strip
        if self.feedback:
            fb_col = GREEN if "✓" in self.feedback else CORAL
            draw_rounded_rect(self.screen, fb_col, (rx, 195, rw, 36), 8, alpha=30)
            pygame.draw.rect(self.screen, fb_col, (rx, 195, rw, 36), 1, border_radius=8)
            draw_text(self.screen, self.feedback, F_SMALL, fb_col, rx+rw//2, 203, align="center")
        else:
            # Phase hint
            hints = {
                "imaging": "💡 Consider: mechanism, tissue type, clinical urgency",
                "diagnosis": "💡 Consider: symptoms, mechanism, positive tests",
                "treatment": "💡 Consider: grade of injury, athlete's goals, evidence base"
            }
            draw_text(self.screen, hints[self.phase], F_TINY, DGREY, rx+rw//2, 207, align="center")

        # Option buttons
        if not self.buttons:
            self.build_game_buttons()

        mouse = pygame.mouse.get_pos()
        for btn, opt in self.buttons:
            btn.check(mouse)
            btn.draw(self.screen)

        # Time warning pulse
        if self.time_left < 10:
            alpha = int(pulse(self.t, 4) * 60)
            draw_rounded_rect(self.screen, CORAL, (rx, 68, rw, H-80), 14, alpha=alpha)

    # ── INSIGHT SCREEN ────────────────────────────────────────────────────────
    def draw_insight(self):
        self.draw_bg()
        self.draw_topbar()
        case = self.current_case()

        draw_rounded_rect(self.screen, PANEL, (60, 75, W-120, 560), 16)
        pygame.draw.rect(self.screen, ACCENT, (60, 75, W-120, 3))

        draw_text(self.screen, "✓ Case Complete — Clinical Summary", F_HEAD, ACCENT, W//2, 88, align="center")

        col_w = (W-160)//2
        # Left — answers
        lx = 80
        y = 130
        draw_text(self.screen, "YOUR DECISIONS", F_TINY, ACCENT, lx, y); y += 22

        phases_info = [
            ("Imaging", "imaging", case["correct_imaging"]),
            ("Diagnosis", "diagnosis", case["correct_diagnosis"]),
            ("Treatment", "treatment", case["correct_treatment"]),
        ]
        for ph, key, correct in phases_info:
            is_correct = self.phase_correct.get(key)
            col = GREEN if is_correct else CORAL
            icon = "✓" if is_correct else "✗"
            draw_rounded_rect(self.screen, DGREY, (lx, y, col_w-20, 52), 8)
            pygame.draw.rect(self.screen, col, (lx, y, 4, 52), border_radius=8)
            draw_text(self.screen, ph, F_TINY, LGREY, lx+14, y+4)
            draw_text(self.screen, icon + " " + correct, F_SMALL, col, lx+14, y+22)
            y += 64

        # Right — AI insight
        rx = lx + col_w + 10
        y = 130
        draw_text(self.screen, "AI INSIGHT", F_TINY, PURPLE, rx, y); y += 22
        draw_rounded_rect(self.screen, CARD, (rx, y, col_w, 180), 10)
        pygame.draw.rect(self.screen, PURPLE, (rx, y, 4, 180), border_radius=10)
        draw_text(self.screen, "🤖", F_BODY, PURPLE, rx+12, y+8)
        draw_text(self.screen, case["ai_insight"], F_SMALL, LGREY, rx+14, y+36, max_width=col_w-20)
        y += 200

        draw_text(self.screen, "IMAGING RATIONALE", F_TINY, AMBER, rx, y); y += 22
        draw_rounded_rect(self.screen, CARD, (rx, y, col_w, 80), 10)
        pygame.draw.rect(self.screen, AMBER, (rx, y, 4, 80), border_radius=10)
        draw_text(self.screen, case["imaging_reason"], F_TINY, LGREY, rx+14, y+8, max_width=col_w-20)

        # Score gained
        pts = sum(10 for v in self.phase_correct.values() if v)
        speed_bonus = max(0, int((self.time_left/self.time_limit) * 5))
        draw_rounded_rect(self.screen, ACCENT, (W//2-140, 530, 280, 50), 12, alpha=30)
        pygame.draw.rect(self.screen, ACCENT, (W//2-140, 530, 280, 50), 1, border_radius=12)
        draw_text(self.screen, f"+{pts} pts  (speed bonus +{speed_bonus})", F_HEAD, ACCENT, W//2, 542, align="center")

        self.next_btn = Button((W//2-90, 596, 180, 42), "Next Case →" if self.case_idx < self.total_cases-1 else "See Results →", ACCENT, BG, 10, F_BODY)
        self.next_btn.draw(self.screen)

    # ── RESULT SCREEN ─────────────────────────────────────────────────────────
    def draw_result(self):
        self.draw_bg()
        draw_rounded_rect(self.screen, PANEL, (W//2-340, 50, 680, 590), 20)
        pygame.draw.rect(self.screen, ACCENT, (W//2-340, 50, 680, 4), border_radius=20)

        draw_text(self.screen, "Game Complete!", F_TITLE, WHITE, W//2, 70, align="center")

        grade_thresholds = [(90, "Elite Clinician", ACCENT), (70, "Competent", GREEN), (50, "Developing", AMBER), (0, "Keep Studying", CORAL)]
        pct = (self.score / (self.total_cases * 35)) * 100
        grade, grade_label, grade_col = next((g,l,c) for t,l,c in grade_thresholds for g in [pct] if g >= t)
        g, l, c = next((pct, label, col) for threshold, label, col in grade_thresholds if pct >= threshold)

        # Big score
        draw_rounded_rect(self.screen, CARD, (W//2-120, 115, 240, 100), 16)
        pygame.draw.rect(self.screen, c, (W//2-120, 115, 240, 100), 2, border_radius=16)
        draw_text(self.screen, str(self.score), F_BIG, c, W//2, 125, align="center")
        draw_text(self.screen, "TOTAL SCORE", F_TINY, LGREY, W//2, 192, align="center")

        draw_text(self.screen, l, F_HEAD, c, W//2, 228, align="center")
        draw_text(self.screen, f"Accuracy: {g:.0f}%  ·  Max Streak: {self.max_streak}", F_SMALL, LGREY, W//2, 254, align="center")

        # Per-case breakdown
        y = 290
        draw_text(self.screen, "Case Breakdown", F_BODY, WHITE, W//2, y, align="center"); y += 30
        for i, (pts, sc) in enumerate(self.case_scores):
            case = self.cases[i]
            bar_max = 340
            bar_filled = int((pts / 35) * bar_max)
            col_bar = GREEN if pts >= 25 else AMBER if pts >= 15 else CORAL
            draw_rounded_rect(self.screen, DGREY, (W//2-170, y, bar_max, 18), 4)
            draw_rounded_rect(self.screen, col_bar, (W//2-170, y, bar_filled, 18), 4)
            label = f"{case['icon']} {case['sport'][:12]}"
            draw_text(self.screen, label, F_TINY, WHITE, W//2-175, y+2, align="right")
            draw_text(self.screen, f"{pts}pt", F_TINY, col_bar, W//2+180, y+2)
            y += 26

        # Buttons
        self.restart_btn = Button((W//2-170, 572, 160, 44), "▶ Play Again", ACCENT, BG, 10, F_BODY)
        self.menu_btn    = Button((W//2+10,  572, 160, 44), "⌂ Menu",       CARD, WHITE, 10, F_BODY, DGREY)
        self.restart_btn.draw(self.screen)
        self.menu_btn.draw(self.screen)

        # Creator credit
        draw_text(self.screen, "OrthoSport AI Clinic · Muhammad Ebadur Rahman Siddiqui · OrthoAI", F_TINY, DGREY, W//2, 628, align="center")

    # ── MAIN LOOP ─────────────────────────────────────────────────────────────
    def run(self):
        mouse = (0,0)
        while True:
            dt = self.clock.tick(FPS) / 1000.0
            self.t += dt
            mouse = pygame.mouse.get_pos()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    pos = event.pos

                    if self.state == "menu":
                        if hasattr(self, "start_btn") and self.start_btn.click(pos):
                            self.state = "game"
                            self.phase = "imaging"
                            self.buttons = []
                            self.case_start = time.time()
                        if hasattr(self, "credits_btn") and self.credits_btn.click(pos):
                            self.state = "credits"

                    elif self.state == "credits":
                        if hasattr(self, "back_btn") and self.back_btn.click(pos):
                            self.state = "menu"

                    elif self.state == "game":
                        case = self.current_case()
                        for btn, opt in self.buttons:
                            if btn.click(pos):
                                self.handle_answer(opt, pos)
                                break

                    elif self.state == "insight":
                        if hasattr(self, "next_btn") and self.next_btn.click(pos):
                            self.advance_case()

                    elif self.state == "result":
                        if hasattr(self, "restart_btn") and self.restart_btn.click(pos):
                            self.__init__()
                            self.state = "game"
                            self.case_start = time.time()
                        if hasattr(self, "menu_btn") and self.menu_btn.click(pos):
                            self.__init__()
                            self.state = "menu"

            # Timeout
            if self.state == "game":
                elapsed = time.time() - self.case_start
                if elapsed >= self.time_limit:
                    self.handle_timeout()

            # Feedback timer
            if self.feedback_timer > 0:
                self.feedback_timer -= dt
                if self.feedback_timer <= 0:
                    self.feedback = None

            self.update_particles()

            # Draw
            if self.state == "menu":
                self.draw_menu()
                if hasattr(self, "start_btn"): self.start_btn.check(mouse)
                if hasattr(self, "credits_btn"): self.credits_btn.check(mouse)
            elif self.state == "credits":
                self.draw_credits()
                if hasattr(self, "back_btn"): self.back_btn.check(mouse)
            elif self.state == "game":
                self.draw_game()
            elif self.state == "insight":
                self.draw_insight()
                if hasattr(self, "next_btn"): self.next_btn.check(mouse)
            elif self.state == "result":
                self.draw_result()
                if hasattr(self, "restart_btn"): self.restart_btn.check(mouse)
                if hasattr(self, "menu_btn"): self.menu_btn.check(mouse)

            self.draw_particles()
            pygame.display.flip()

    def handle_answer(self, opt, pos):
        case = self.current_case()
        phase_correct_answer = {
            "imaging": case["correct_imaging"],
            "diagnosis": case["correct_diagnosis"],
            "treatment": case["correct_treatment"]
        }
        correct_ans = phase_correct_answer[self.phase]
        is_correct = (opt == correct_ans)
        self.phase_correct[self.phase] = is_correct

        if is_correct:
            pts = 10
            speed_bonus = max(0, int((self.time_left / self.time_limit) * 5))
            self.score += pts + speed_bonus
            self.streak += 1
            self.max_streak = max(self.max_streak, self.streak)
            self.feedback = f"✓ Correct!  +{pts+speed_bonus} pts"
            self.spawn_particles(pos[0], pos[1], GREEN, 15)
        else:
            self.streak = 0
            self.feedback = f"✗  Correct answer: {correct_ans}"
            self.spawn_particles(pos[0], pos[1], CORAL, 8)

        self.feedback_timer = 1.8
        self.advance_phase()

    def advance_phase(self):
        phase_order = ["imaging", "diagnosis", "treatment"]
        idx = phase_order.index(self.phase)
        if idx < 2:
            self.phase = phase_order[idx+1]
            self.buttons = []
        else:
            # Case complete
            pts = sum(10 for v in self.phase_correct.values() if v)
            speed_bonus = max(0, int((self.time_left/self.time_limit)*5))
            self.case_scores.append((pts + speed_bonus, self.phase_correct.copy()))
            self.state = "insight"

    def handle_timeout(self):
        # Auto-fail all remaining phases
        phase_order = ["imaging", "diagnosis", "treatment"]
        idx = phase_order.index(self.phase)
        for ph in phase_order[idx:]:
            if self.phase_correct.get(ph) is None:
                self.phase_correct[ph] = False
        pts = sum(10 for v in self.phase_correct.values() if v)
        self.case_scores.append((pts, self.phase_correct.copy()))
        self.streak = 0
        self.state = "insight"

    def advance_case(self):
        self.case_idx += 1
        if self.case_idx >= self.total_cases:
            self.state = "result"
        else:
            self.phase = "imaging"
            self.phase_correct = {"imaging": None, "diagnosis": None, "treatment": None}
            self.buttons = []
            self.feedback = None
            self.feedback_timer = 0
            self.case_start = time.time()
            self.state = "game"

# ── ENTRY POINT ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    game = OrthoSportGame()
    game.run()
