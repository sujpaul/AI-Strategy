from manim import *
from PIL import Image

class KanoModeling(Scene):
    def construct(self):
        # Add axes
        axes = Axes(
            x_range=[-5, 6, 4],
            y_range=[-2, 4, 4],
            x_length=10,
            y_length=10,
            axis_config={"include_numbers": False},
            tips=False,
        ).to_edge(LEFT)

        labels = axes.get_axis_labels(x_label="Feature Functionality", y_label="Customer Satisfaction")
        # Add additional axis labels
        #neg_x_label = Text("Feature Dysfunctional", font_size=18).next_to(axes.c2p(-2, 0), LEFT, buff=0.5)
        #neg_y_label = Text("Dissatisfaction", font_size=18).next_to(axes.c2p(0, -3), DOWN, buff=0.5)


        # Add Kano categories
        title = Text("Kano Model", font_size=36).to_edge(UP)
        must_have_label = Text("Must-Have", font_size=20).set_color(YELLOW).to_corner(UL)
        performance_label = Text("Performance", font_size=20).set_color(GREEN).shift(UP * 2.5 + RIGHT * 4)
        excitement_label = Text("Excitement", font_size=20).set_color(RED).shift(UP * 3 + RIGHT * 3.5)

        # Draw Kano categories
        must_have_curve = axes.plot(
            lambda x: 0 if x <= 4 else (x - 4),
            x_range=[0, 5],
            color=YELLOW,
        )

        performance_curve = axes.plot(
            lambda x: x - 1,
            x_range=[0, 5],
            color=GREEN,
        )

        excitement_curve = axes.plot(
            lambda x: 3 * (x ** 0.5) - 1,
            x_range=[0, 5],
            color=RED,
        )

        # Add customer satisfaction thresholds
        neutral_line = axes.plot(lambda x: 0, x_range=[0, 5], color=BLUE, stroke_width=2)
        neutral_label = Text("Neutral Satisfaction", font_size=18).set_color(BLUE).shift(UP * 0.5 + RIGHT * 3)

        # Add all elements to the scene
        #self.play(Write(title))
        #self.play(Create(axes), Write(labels), Write(neg_x_label), Write(neg_y_label))
        self.play(Create(must_have_curve_initial), Write(must_have_label))
        self.play(Create(axes), Write(labels))
        self.play(Create(must_have_curve), Write(must_have_label))
        self.play(Create(performance_curve), Write(performance_label))
        self.play(Create(excitement_curve), Write(excitement_label))
        self.play(Create(neutral_line), Write(neutral_label))

        # Annotate feature examples
        '''must_have_point = Dot(point=axes.coords_to_point(2, 0), color=YELLOW)
        must_have_text = Text("Login", font_size=14).next_to(must_have_point, DOWN)

        performance_point = Dot(point=axes.coords_to_point(3, 2), color=GREEN)
        performance_text = Text("Page Load Speed", font_size=14).next_to(performance_point, UP)

        excitement_point = Dot(point=axes.coords_to_point(4, 3), color=RED)
        excitement_text = Text("Dark Mode", font_size=14).next_to(excitement_point, UP)

        self.play(Create(must_have_point), Write(must_have_text))
        self.play(Create(performance_point), Write(performance_text))
        self.play(Create(excitement_point), Write(excitement_text))

        # Hold the final view for a few seconds
        self.wait(3)
        '''

# Load the PNG file
#img = Image.open("image.png")

# Save it as a JPEG
#img.save("output_image.jpg", "JPEG")