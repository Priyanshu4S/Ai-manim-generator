from manim import *
import numpy as np

class SquareWaveFourierSeries(Scene):
    def construct(self):
        # --- Configuration ---
        x_min = -PI
        x_max = PI
        y_min = -1.5
        y_max = 1.5
        x_step = PI / 4
        y_step = 0.5
        square_wave_target_amplitude = 1.0 # The target amplitude for the ideal square wave
        # The overall scaling factor for the Fourier series of a square wave
        # f(x) = (4A/pi) * sum( (1/n) * sin(n*omega*x) ) for odd n
        # Here, omega=1, A=square_wave_target_amplitude
        fourier_scale_factor = (4 * square_wave_target_amplitude) / PI

        # --- Setup NumberPlane for plotting ---
        plane = NumberPlane(
            x_range=[x_min, x_max, x_step],
            y_range=[y_min, y_max, y_step],
            x_length=10,
            y_length=6,
            axis_config={"include_numbers": True},
        ).add_coordinates()
        plane.axes.set_color(GREY)

        self.play(Create(plane, run_time=1.5))
        self.wait(0.5)

        # --- Text Labels for explanation ---
        title = Text("Fourier Series for a Square Wave", font_size=40).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        sum_label_text = Text("Cumulative Sum:", font_size=30).to_corner(UL).shift(DOWN * 0.5)
        term_label_text = Text("0 terms added", font_size=30).next_to(sum_label_text, DOWN, buff=0.4)
        self.add(sum_label_text, term_label_text)

        # --- Colors for each harmonic ---
        # Providing enough colors for at least 5 terms
        harmonic_colors = [RED, GREEN, BLUE, YELLOW, PURPLE, ORANGE, PINK]

        # --- Initial State: The cumulative sum starts at zero ---
        # The function that represents the current cumulative sum (initially zero)
        current_sum_func = lambda x: 0
        current_sum_graph = plane.plot(current_sum_func, color=WHITE, stroke_width=5)
        self.add(current_sum_graph) # Add the initial zero line to the scene

        # --- Harmonic Synthesis Loop (for at least the first 5 terms) ---
        harmonics_to_add = [1, 3, 5, 7, 9] # The odd harmonic numbers
        total_harmonics_added = 0 # Counter for the number of terms added

        for i, n in enumerate(harmonics_to_add):
            total_harmonics_added += 1
            current_color = harmonic_colors[i % len(harmonic_colors)] # Cycle through defined colors

            # Calculate the coefficient for the current harmonic term
            harmonic_coeff = fourier_scale_factor / n
            
            # Define the function for the new harmonic (capturing n and coeff for this iteration)
            new_harmonic_func = lambda x, current_n=n, current_coeff=harmonic_coeff: current_coeff * np.sin(current_n * x)
            
            # Create the graph for the new harmonic
            new_harmonic_graph = plane.plot(new_harmonic_func, color=current_color, stroke_width=3)

            # Define the function for the updated cumulative sum
            # (capturing the previous sum function and the new harmonic function for this iteration)
            prev_sum_f = current_sum_func
            updated_sum_func = lambda x, psf=prev_sum_f, nhf=new_harmonic_func: psf(x) + nhf(x)
            
            # Create the graph for the updated cumulative sum, which will be the target for transformation
            target_sum_graph = plane.plot(updated_sum_func, color=WHITE, stroke_width=5)

            # --- Animations for adding each harmonic ---
            # Update term label to indicate which harmonic is currently being added
            new_term_label_phase1 = Text(f"Adding {n}th Harmonic", font_size=30).next_to(sum_label_text, DOWN, buff=0.4)
            self.play(Transform(term_label_text, new_term_label_phase1))

            # Draw the new individual harmonic wave
            self.play(Create(new_harmonic_graph))
            self.wait(0.5)

            # Transform the current cumulative sum graph to the new one, and fade out the individual harmonic
            self.play(
                Transform(current_sum_graph, target_sum_graph),
                FadeOut(new_harmonic_graph)
            )
            self.wait(1)

            # Crucially, update `current_sum_func` to reference the newly computed sum function for the next iteration
            current_sum_func = updated_sum_func
            
            # Update term label to show the total number of terms contributing to the sum
            new_term_label_phase2 = Text(f"{total_harmonics_added} terms total", font_size=30).next_to(sum_label_text, DOWN, buff=0.4)
            self.play(Transform(term_label_text, new_term_label_phase2))
            self.wait(0.5)

        # --- Final touches: show the ideal square wave for comparison ---
        # Manually drawing the square wave segments to clearly represent discontinuity
        ideal_square_wave_left = plane.plot(lambda x: -square_wave_target_amplitude, x_range=[x_min, 0], color=GREY_A, stroke_width=4)
        ideal_square_wave_right = plane.plot(lambda x: square_wave_target_amplitude, x_range=[0, x_max], color=GREY_A, stroke_width=4)
        ideal_square_wave = VGroup(ideal_square_wave_left, ideal_square_wave_right)
        
        final_label = Text("Approaching the Ideal Square Wave", font_size=35).to_edge(DR).shift(UP * 0.5)
        
        self.play(
            FadeIn(ideal_square_wave),
            Write(final_label)
        )
        self.wait(2)

        # --- Clean up the scene ---
        self.play(
            FadeOut(title),
            FadeOut(sum_label_text),
            FadeOut(term_label_text),
            FadeOut(final_label),
            FadeOut(ideal_square_wave),
            FadeOut(current_sum_graph),
            FadeOut(plane)
        )
        self.wait(1)