from manim import *

class GANArchitecture(Scene):
    def construct(self):
        # Generator Block
        generator = Rectangle(width=2.5, height=1.5, color=BLUE).move_to(LEFT * 3)
        generator_text = Text("Generator", font_size=24).move_to(generator.get_center())

        # Discriminator Block
        discriminator = Rectangle(width=2.5, height=1.5, color=RED).move_to(RIGHT * 3)
        discriminator_text = Text("Discriminator", font_size=24).move_to(discriminator.get_center())

        # Real Data Block
        real_data_box = Square(side_length=1.5, color=GREEN).move_to(UP * 2.5 + RIGHT * 3)
        real_data_text = Text("Real Data", font_size=20).move_to(real_data_box.get_center())

        # Decision (Real / Fake?) Block
        decision_rhombus = Polygon(
            [-1, 0.5, 0], [1, 0.5, 0], [0, -0.5, 0], [0, -0.5, 0], [-1, 0.5, 0], color=WHITE
        ).scale(1.2).move_to(RIGHT * 5)
        decision_text = Text("Real / Fake?", font_size=20).move_to(decision_rhombus.get_center())

        # Arrows
        noise_arrow = Arrow(LEFT * 5, generator.get_left(), buff=0.1, color=WHITE)
        fake_data_arrow = Arrow(generator.get_right(), discriminator.get_left(), buff=0.1, color=WHITE)
        real_data_arrow = Arrow(real_data_box.get_bottom(), discriminator.get_top(), buff=0.1, color=GREEN)
        decision_arrow = Arrow(discriminator.get_right(), decision_rhombus.get_left(), buff=0.1, color=WHITE)

        # Feedback arrow (from Decision block back to Generator)
        feedback_arrow = CurvedArrow(decision_rhombus.get_bottom(), generator.get_top(), angle=-2, color=YELLOW)

        # Labels
        noise_label = Text("Noise (z)", font_size=20).next_to(noise_arrow, UP)
        fake_data_label = Text("Fake Data", font_size=20).next_to(fake_data_arrow, UP)
        real_data_label = Text("Real Data", font_size=20).next_to(real_data_arrow, RIGHT)
        feedback_label = Text("Feedback", font_size=18, color=YELLOW).next_to(feedback_arrow, LEFT)

        # Add elements to scene (instead of animations)
        self.add(generator, generator_text)
        self.add(discriminator, discriminator_text)
        self.add(real_data_box, real_data_text)
        self.add(decision_rhombus, decision_text)

        self.add(noise_arrow, fake_data_arrow, real_data_arrow, decision_arrow, feedback_arrow)
        self.add(noise_label, fake_data_label, real_data_label, feedback_label)

        # Save as an image
        self.get_image()

    def get_image(self):
        self.camera.capture_mobjects(self.mobjects, "C:\\xxx\\xxxx\\xxx\\GAN_Architecture.png")
