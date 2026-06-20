from manim import *

class PythagoreanTheoremProof(Scene):
    def construct(self):
        a = 2.5
        b = 3.5

        title = Text("Visual Proof of the Pythagorean Theorem", font_size=40)
        self.play(Write(title))
        self.wait(1)
        self.play(FadeOut(title))

        # --- Part 1: Setup ---
        side_length_ab = a + b
        large_square = Square(side_length=side_length_ab, color=WHITE)
        large_square.move_to(ORIGIN)

        square_a = Square(side_length=a, color=BLUE, fill_opacity=0.8).align_to(large_square, DL)
        square_b = Square(side_length=b, color=RED, fill_opacity=0.8).align_to(large_square, UR)
        rect_ab1 = Rectangle(width=b, height=a, color=GREEN, fill_opacity=0.8).next_to(square_a, RIGHT, buff=0).align_to(square_a, DOWN)
        rect_ab2 = Rectangle(width=a, height=b, color=GREEN, fill_opacity=0.8).next_to(square_a, UP, buff=0).align_to(square_a, LEFT)

        label_a_sq = MathTex("a^2", font_size=36).move_to(square_a)
        label_b_sq = MathTex("b^2", font_size=36).move_to(square_b)
        label_ab1 = MathTex("ab", font_size=36).move_to(rect_ab1)
        label_ab2 = MathTex("ab", font_size=36).move_to(rect_ab2)
        group1_labels = VGroup(label_a_sq, label_b_sq, label_ab1, label_ab2)

        # --- Correction 3: Explicit Side Length Labels (Perimeter) ---
        brace_left_a = Brace(square_a, LEFT)
        tex_left_a = brace_left_a.get_tex("a")
        brace_left_b = Brace(rect_ab2, LEFT)
        tex_left_b = brace_left_b.get_tex("b")
        
        brace_bot_a = Brace(square_a, DOWN)
        tex_bot_a = brace_bot_a.get_tex("a")
        brace_bot_b = Brace(rect_ab1, DOWN)
        tex_bot_b = brace_bot_b.get_tex("b")
        
        perimeter_braces = VGroup(brace_left_a, tex_left_a, brace_left_b, tex_left_b, 
                                  brace_bot_a, tex_bot_a, brace_bot_b, tex_bot_b)

        self.play(Create(large_square))
        self.play(Write(perimeter_braces))
        self.wait(0.5)

        self.play(
            FadeIn(square_a, shift=DL), FadeIn(square_b, shift=UR),
            FadeIn(rect_ab1, shift=DR), FadeIn(rect_ab2, shift=UL),
            lag_ratio=0.5
        )
        self.play(Write(group1_labels))

        area_formula1 = MathTex(r"\text{Total Area} = a^2 + b^2 + 2ab", font_size=40).to_edge(UP)
        self.play(Write(area_formula1))
        self.wait(2)

        # --- Part 2: Rearrange to show c^2 + 2ab ---
        self.play(FadeOut(area_formula1), FadeOut(group1_labels))
        self.play(FadeOut(square_a), FadeOut(square_b), FadeOut(rect_ab1), FadeOut(rect_ab2))

        dl, dr = large_square.get_corner(DL), large_square.get_corner(DR)
        ul, ur = large_square.get_corner(UL), large_square.get_corner(UR)

        tri1 = Polygon(dl, dl + a * RIGHT, dl + b * UP, color=PURPLE, fill_opacity=0.8)
        tri2 = Polygon(dr, dr + b * LEFT, dr + a * UP, color=PURPLE, fill_opacity=0.8)
        tri3 = Polygon(ul, ul + b * RIGHT, ul + a * DOWN, color=PURPLE, fill_opacity=0.8)
        tri4 = Polygon(ur, ur + a * LEFT, ur + b * DOWN, color=PURPLE, fill_opacity=0.8)
        group_triangles = VGroup(tri1, tri2, tri3, tri4)

        c_square = Polygon(
            dl + a * RIGHT + b * UP, dr + b * LEFT + a * UP,
            ur + a * LEFT + b * DOWN, ul + b * RIGHT + a * DOWN,
            color=YELLOW, fill_opacity=0.8
        )
        self.play(FadeIn(group_triangles), FadeIn(c_square))

        # --- Correction 4: Proper Label Positioning (Centroids) ---
        # The center of mass of a right triangle is at 1/3 of the base and height from the right angle.
        label_tri1 = MathTex(r"\frac{ab}{2}", font_size=28).move_to(dl + (a/3) * RIGHT + (b/3) * UP)
        label_tri2 = MathTex(r"\frac{ab}{2}", font_size=28).move_to(dr + (b/3) * LEFT + (a/3) * UP)
        label_tri3 = MathTex(r"\frac{ab}{2}", font_size=28).move_to(ul + (b/3) * RIGHT + (a/3) * DOWN)
        label_tri4 = MathTex(r"\frac{ab}{2}", font_size=28).move_to(ur + (a/3) * LEFT + (b/3) * DOWN)
        labels_triangles_area = VGroup(label_tri1, label_tri2, label_tri3, label_tri4)
        
        label_c_sq = MathTex("c^2", font_size=44, color=YELLOW).move_to(c_square.get_center())
        
        # Add a subtle explicit 'c' label to an inner hypotenuse
        hyp_center = (dl + a * RIGHT + dl + b * UP) / 2
        label_c_side = MathTex("c", font_size=28).move_to(hyp_center).shift(UR*0.2)

        self.play(Write(labels_triangles_area), Write(label_c_sq), FadeIn(label_c_side))

        area_formula2 = MathTex(r"\text{Total Area} = 4\left(\frac{ab}{2}\right) + c^2 = 2ab + c^2", font_size=40).to_edge(UP)
        self.play(Write(area_formula2))
        self.wait(2)

        # --- Part 3: Conclusion ---
        self.play(
            FadeOut(labels_triangles_area), FadeOut(label_c_sq), 
            FadeOut(area_formula2), FadeOut(label_c_side),
            FadeOut(group_triangles), FadeOut(c_square), 
            FadeOut(large_square), FadeOut(perimeter_braces)
        )

        # --- Correction 5: Logical Equation Layout (Horizontal Build-up) ---
        eq_full = MathTex("a^2", "+", "b^2", "+", "2ab", "=", "2ab", "+", "c^2", font_size=50)
        
        self.play(Write(eq_full[0:5])) # Left side
        self.wait(0.5)
        self.play(Write(eq_full[5]))   # Equals sign
        self.wait(0.5)
        self.play(Write(eq_full[6:9])) # Right side
        self.wait(1.5)

        # Cross out 2ab on both sides
        cross_left = Cross(eq_full[4], color=RED, stroke_width=6)
        cross_right = Cross(eq_full[6], color=RED, stroke_width=6)
        self.play(Create(cross_left), Create(cross_right))
        self.wait(1)

        # --- Correction 1 & 2: Smooth Tex Transformation & Clean Final State ---
        # TransformMatchingTex maps matching strings and neatly fades out mismatched ones.
        eq_final = MathTex("a^2", "+", "b^2", "=", "c^2", font_size=60, color=YELLOW)
        
        self.play(
            FadeOut(cross_left), FadeOut(cross_right),
            TransformMatchingTex(eq_full, eq_final)
        )
        self.wait(0.5)

        # Emphasize the final theorem to prevent ambiguous endings
        frame = SurroundingRectangle(eq_final, color=YELLOW, buff=0.5)
        self.play(Create(frame))
        self.wait(3)

        self.play(FadeOut(eq_final), FadeOut(frame))
        self.wait(1)