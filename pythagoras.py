from manim import *

class PythagoreanTheoremProof(Scene):
    def construct(self):
        # Constants for side lengths
        a = 2.5
        b = 3.5

        # Title
        title = Text("Visual Proof of the Pythagorean Theorem", font_size=40)
        self.play(Write(title))
        self.wait(1)
        self.play(FadeOut(title))

        # --- Part 1: Setup - The Large Square and its components (a² + b² + 2ab) ---

        # Create the large square of side (a+b)
        side_length_ab = a + b
        large_square = Square(side_length=side_length_ab, color=WHITE)
        large_square.move_to(ORIGIN)

        # Components for the first decomposition
        square_a = Square(side_length=a, color=BLUE, fill_opacity=0.8)
        square_a.align_to(large_square, DL) # Bottom-left corner

        square_b = Square(side_length=b, color=RED, fill_opacity=0.8)
        square_b.align_to(large_square, UR) # Top-right corner

        rect_ab1 = Rectangle(width=b, height=a, color=GREEN, fill_opacity=0.8)
        rect_ab1.next_to(square_a, RIGHT, buff=0).align_to(square_a, DOWN)

        rect_ab2 = Rectangle(width=a, height=b, color=GREEN, fill_opacity=0.8)
        rect_ab2.next_to(square_a, UP, buff=0).align_to(square_a, LEFT)

        # Labels for the components
        label_a_sq = Text("a²", font_size=30).move_to(square_a)
        label_b_sq = Text("b²", font_size=30).move_to(square_b)
        label_ab1 = Text("ab", font_size=30).move_to(rect_ab1)
        label_ab2 = Text("ab", font_size=30).move_to(rect_ab2)

        group1_labels = VGroup(label_a_sq, label_b_sq, label_ab1, label_ab2)

        # Show the large square outline
        self.play(Create(large_square))
        self.wait(0.5)

        # Animate placing the components
        self.play(
            FadeIn(square_a, shift=DL),
            FadeIn(square_b, shift=UR),
            FadeIn(rect_ab1, shift=DR),
            FadeIn(rect_ab2, shift=UL),
            lag_ratio=0.5
        )
        self.play(Write(group1_labels))

        # Display the first area formula
        area_formula1 = Text("Total Area = a² + b² + 2ab", font_size=35).to_edge(UP)
        self.play(Write(area_formula1))
        self.wait(2)

        # --- Part 2: Rearrange to show c^2 + 2ab ---

        self.play(FadeOut(area_formula1), FadeOut(group1_labels))

        # Hide the previous components
        self.play(FadeOut(square_a), FadeOut(square_b), FadeOut(rect_ab1), FadeOut(rect_ab2))

        # Get corner points of the large square for triangle placement
        dl = large_square.get_corner(DL)
        dr = large_square.get_corner(DR)
        ul = large_square.get_corner(UL)
        ur = large_square.get_corner(UR)

        # Create the four right triangles (legs a and b, hypotenuse c)
        tri1 = Polygon(dl, dl + a * RIGHT, dl + b * UP, color=PURPLE, fill_opacity=0.8)
        tri2 = Polygon(dr, dr + b * LEFT, dr + a * UP, color=PURPLE, fill_opacity=0.8)
        tri3 = Polygon(ul, ul + b * RIGHT, ul + a * DOWN, color=PURPLE, fill_opacity=0.8)
        tri4 = Polygon(ur, ur + a * LEFT, ur + b * DOWN, color=PURPLE, fill_opacity=0.8)

        group_triangles = VGroup(tri1, tri2, tri3, tri4)

        # Create the central square (c^2) formed by the hypotenuses
        c_square = Polygon(
            dl + a * RIGHT + b * UP,
            dr + b * LEFT + a * UP,
            ur + a * LEFT + b * DOWN,
            ul + b * RIGHT + a * DOWN,
            color=YELLOW,
            fill_opacity=0.8
        )
        
        # Animate placing the triangles and the central square
        self.play(
            FadeIn(group_triangles),
            FadeIn(c_square)
        )

        # Labels for the new arrangement
        labels_triangles_area = VGroup(
            Text("ab/2", font_size=24).move_to(tri1),
            Text("ab/2", font_size=24).move_to(tri2),
            Text("ab/2", font_size=24).move_to(tri3),
            Text("ab/2", font_size=24).move_to(tri4)
        )
        label_c_sq = Text("c²", font_size=40, color=YELLOW).move_to(c_square)

        self.play(Write(labels_triangles_area), Write(label_c_sq))

        # Display the second area formula
        area_formula2 = Text("Total Area = 4(ab/2) + c² = 2ab + c²", font_size=35).to_edge(UP)
        self.play(Write(area_formula2))
        self.wait(2)

        # --- Part 3: Conclusion (a² + b² = c²) ---

        self.play(FadeOut(labels_triangles_area), FadeOut(label_c_sq), FadeOut(area_formula2))
        
        # Fade out the geometric arrangement
        self.play(FadeOut(group_triangles), FadeOut(c_square), FadeOut(large_square))

        # Show both area formulas side-by-side
        formula1_text = Text("a² + b² + 2ab", font_size=40).shift(UP)
        formula2_text = Text("2ab + c²", font_size=40).shift(DOWN)
        equal_sign = Text("=", font_size=40).move_to(ORIGIN)

        self.play(Write(formula1_text), Write(formula2_text), Write(equal_sign))
        self.wait(1.5)

        # Combine into one equation
        equation_combined = Text("a² + b² + 2ab = 2ab + c²", font_size=40)
        self.play(ReplacementTransform(VGroup(formula1_text, formula2_text, equal_sign), equation_combined))
        self.wait(1.5)

        # Highlight and remove '2ab' from both sides
        cross_out_2ab_left = Cross(equation_combined[6:10], stroke_width=4, color=RED) # "2ab" on left
        cross_out_2ab_right = Cross(equation_combined[11:15], stroke_width=4, color=RED) # "2ab" on right
        
        self.play(Create(cross_out_2ab_left), Create(cross_out_2ab_right))
        self.wait(1)

        # Extract remaining parts for final equation
        final_a_sq_b_sq = VGroup(equation_combined[0:2], equation_combined[3:6]).copy() # "a²", "+", "b²"
        final_c_sq = equation_combined[16:18].copy() # "c²"
        final_equal = equation_combined[10].copy() # "="

        # Position for the final equation
        final_equation = Text("a² + b² = c²", font_size=50, color=YELLOW)
        final_equation.move_to(equation_combined) # Center at previous equation's position

        # Animate the transformation to the final equation
        self.play(
            Transform(final_a_sq_b_sq, final_equation[0:6]), # Transform "a²+b²"
            Transform(final_equal, final_equation[6]), # Transform "="
            Transform(final_c_sq, final_equation[7:9]), # Transform "c²"
            FadeOut(equation_combined[6:10]), # Fade out left "2ab" text
            FadeOut(equation_combined[11:15]), # Fade out right "2ab" text
            FadeOut(cross_out_2ab_left),
            FadeOut(cross_out_2ab_right),
            FadeOut(equation_combined) # Fade out the original equation object itself (excluding parts being transformed)
        )
        self.wait(3)

        self.play(FadeOut(final_a_sq_b_sq, final_equal, final_c_sq))
        self.wait(1)