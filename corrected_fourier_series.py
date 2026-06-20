from manim import *
import numpy as np

class SquareWaveFourierSeries(Scene):
    def construct(self):
        # --- Configuration ---
        x_min, x_max = -PI, PI
        y_min, y_max = -1.5, 1.5
        x_step = PI / 4
        y_step = 0.5
        square_wave_target_amplitude = 1.0 
        fourier_scale_factor = (4 * square_wave_target_amplitude) / PI

        # --- Correction 1: Readable X-Axis Labels ---
        plane = NumberPlane(
            x_range=[x_min, x_max, x_step],
            y_range=[y_min, y_max, y_step],
            x_length=10,
            y_length=5, # Reduced length slightly to make room for bottom equation
            axis_config={"include_numbers": False}, # Turned off raw decimals
        ).add_coordinates(None, np.arange(y_min, y_max+0.1, y_step)) # Keep Y-axis numbers
        
        plane.axes.set_color(GREY)
        plane.shift(UP * 0.5) # Shift graph up to make room for equations

        # Add symbolic Pi labels to X-axis
        x_vals = [-PI, -PI/2, 0, PI/2, PI]
        x_texs = [r"-\pi", r"-\frac{\pi}{2}", r"0", r"\frac{\pi}{2}", r"\pi"]
        x_labels = VGroup()
        for x, tex in zip(x_vals, x_texs):
            if x != 0: # Skip 0 to avoid clutter with origin
                label = MathTex(tex, font_size=28).next_to(plane.c2p(x, 0), DOWN, buff=0.2)
                x_labels.add(label)

        self.play(Create(plane, run_time=1.5), Write(x_labels))
        self.wait(0.5)

        # --- Text Labels ---
        title = Text("Fourier Series for a Square Wave", font_size=40).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        sum_label_text = Text("Cumulative Sum:", font_size=30).to_corner(UL).shift(DOWN * 0.5)
        term_label_text = Text("0 terms added", font_size=30).next_to(sum_label_text, DOWN, buff=0.4)
        self.add(sum_label_text, term_label_text)

        # --- Correction 4: High Contrast Colors ---
        # Replaced dark blues and purples with bright, highly visible neon colors
        harmonic_colors = [CYAN, YELLOW, GREEN, PINK, ORANGE]

        current_sum_func = lambda x: 0
        current_sum_graph = plane.plot(current_sum_func, color=WHITE, stroke_width=5)
        self.add(current_sum_graph)

        # --- Correction 2: Grammatical Ordinals ---
        def get_ordinal(n):
            if 11 <= (n % 100) <= 13: return f"{n}th"
            return f"{n}" + {1:"st", 2:"nd", 3:"rd"}.get(n % 10, "th")

        # --- Correction 5: Dynamic Equation Builder Setup ---
        eq_group = VGroup()
        eq_prefix = MathTex(r"f(x) \approx ", font_size=32)
        eq_group.add(eq_prefix)
        eq_group.to_edge(DOWN).shift(UP * 0.2)
        self.play(Write(eq_group))

        harmonics_to_add = [1, 3, 5, 7, 9]
        total_harmonics_added = 0

        for i, n in enumerate(harmonics_to_add):
            total_harmonics_added += 1
            current_color = harmonic_colors[i % len(harmonic_colors)] 
            harmonic_coeff = fourier_scale_factor / n
            
            new_harmonic_func = lambda x, current_n=n, current_coeff=harmonic_coeff: current_coeff * np.sin(current_n * x)
            new_harmonic_graph = plane.plot(new_harmonic_func, color=current_color, stroke_width=3)

            prev_sum_f = current_sum_func
            updated_sum_func = lambda x, psf=prev_sum_f, nhf=new_harmonic_func: psf(x) + nhf(x)
            target_sum_graph = plane.plot(updated_sum_func, color=WHITE, stroke_width=5)

            # --- Correction 3: Strict Text Transitions ---
            # Fade Out completely before Fading In to prevent overlapping text blobs
            new_term_label_phase1 = Text(f"Adding {get_ordinal(n)} Harmonic", font_size=30).next_to(sum_label_text, DOWN, buff=0.4)
            self.play(FadeOut(term_label_text, run_time=0.3))
            self.play(FadeIn(new_term_label_phase1, run_time=0.3))
            term_label_text = new_term_label_phase1

            # --- Update On-Screen Equation ---
            if n == 1:
                term_str = r"\frac{4}{\pi} \sin(x)"
            else:
                term_str = rf"+ \frac{{4}}{{{n}\pi}} \sin({n}x)"
            
            new_term = MathTex(term_str, font_size=32, color=current_color)
            new_term.next_to(eq_group, RIGHT, buff=0.1)
            
            self.play(Create(new_harmonic_graph), Write(new_term))
            eq_group.add(new_term)
            
            # Recenter the growing equation
            self.play(eq_group.animate.center().to_edge(DOWN).shift(UP * 0.2), run_time=0.5)
            self.wait(0.5)

            # Transform wave
            self.play(
                Transform(current_sum_graph, target_sum_graph),
                FadeOut(new_harmonic_graph)
            )
            self.wait(1)

            current_sum_func = updated_sum_func
            
            new_term_label_phase2 = Text(f"{total_harmonics_added} terms total", font_size=30).next_to(sum_label_text, DOWN, buff=0.4)
            self.play(FadeOut(term_label_text, run_time=0.3))
            self.play(FadeIn(new_term_label_phase2, run_time=0.3))
            term_label_text = new_term_label_phase2
            self.wait(0.5)

        # Final ideal square wave comparison
        ideal_square_wave_left = plane.plot(lambda x: -square_wave_target_amplitude, x_range=[x_min, 0.0], color=GREY_A, stroke_width=4)
        ideal_square_wave_right = plane.plot(lambda x: square_wave_target_amplitude, x_range=[0.0, x_max], color=GREY_A, stroke_width=4)
        
        # Adding vertical segment to connect the discontinuity visually
        ideal_square_wave_vert = Line(plane.c2p(0, -square_wave_target_amplitude), plane.c2p(0, square_wave_target_amplitude), color=GREY_A, stroke_width=4)
        ideal_square_wave = VGroup(ideal_square_wave_left, ideal_square_wave_vert, ideal_square_wave_right)
        
        final_label = Text("Approaching the Ideal Square Wave", font_size=35).to_edge(DR).shift(UP * 1.5 + LEFT * 0.5)
        
        self.play(
            FadeIn(ideal_square_wave),
            Write(final_label)
        )
        self.wait(2)

        self.play(
            FadeOut(title), FadeOut(sum_label_text), FadeOut(term_label_text),
            FadeOut(final_label), FadeOut(ideal_square_wave), FadeOut(current_sum_graph),
            FadeOut(plane), FadeOut(x_labels), FadeOut(eq_group)
        )
        self.wait(1)