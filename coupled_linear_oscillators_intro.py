from manim import *
import numpy as np


class FirstSlide(Scene):
    #first slide

    def spring_between(self, start, end, coils=11, amplitude=0.16):
        start = np.array(start)
        end = np.array(end)
        direction = end - start
        length = np.linalg.norm(direction)
        unit = direction / length
        normal = np.array([-unit[1], unit[0], 0.0])
        points = [start]
        for i in range(1, coils * 2):
            t = i / (coils * 2)
            offset = amplitude if i % 2 else -amplitude
            points.append(start + t * direction + offset * normal)
        points.append(end)
        return VMobject().set_points_as_corners(points)

    def construct(self):
        self.camera.background_color = "#0B1020"

        title = Text(
            "Coupled Linear oscillators",
            font="Segoe UI",
            weight=SEMIBOLD,
            font_size=46,
            color="#F3F6FF",
        )
        title.to_edge(UP, buff=0.9)

        accent = Line(LEFT * 0.15, RIGHT * 0.15, color="#56D6C9", stroke_width=5)
        accent.next_to(title, DOWN, buff=0.25)

        names = Text(
            "Jose Antonio Zalles, Sophie Looker, Lauren Sinclair, Pengkang Xing, "
            "Maddie Aitken, Marvin Omoruyi, Imogen Bergonzi-Gould, Nima Sanei, Kitty Service",
            font="Segoe UI",
            font_size=24,
            color="#AAB6CC",)
        names.scale_to_fit_width(config.frame_width - 0.6)
        names.next_to(accent, DOWN, buff=0.2)

        rail = Line(LEFT * 5.2, RIGHT * 5.2, color="#526078", stroke_width=2)
        rail.shift(DOWN * 1.65)
        wall_left = Line(LEFT * 5.2 + UP * 0.04, LEFT * 5.2 + UP * 1.2,
                         color="#8794AA", stroke_width=4)
        wall_left.shift(DOWN * 1.65)
        wall_right = Line(RIGHT * 5.2 + UP * 0.04, RIGHT * 5.2 + UP * 1.2,
                          color="#8794AA", stroke_width=4)
        wall_right.shift(DOWN * 1.65)

        x1 = ValueTracker(-1.7)
        x2 = ValueTracker(1.5)
        y = -1.05

        mass1 = always_redraw(lambda: RoundedRectangle(
            width=1.25, height=1.05, corner_radius=0.12,
            stroke_color="#69A9FF", stroke_width=2.5,
            fill_color="#19345A", fill_opacity=1,
        ).move_to([x1.get_value(), y, 0]))
        mass2 = always_redraw(lambda: RoundedRectangle(
            width=1.25, height=1.05, corner_radius=0.12,
            stroke_color="#FFB86B", stroke_width=2.5,
            fill_color="#53351F", fill_opacity=1,
        ).move_to([x2.get_value(), y, 0]))

        label1 = always_redraw(lambda: MathTex("m_1", color="#DCE9FF", font_size=36)
                               .move_to(mass1.get_center()))
        label2 = always_redraw(lambda: MathTex("m_2", color="#FFF0DD", font_size=36)
                               .move_to(mass2.get_center()))

        spring_left = always_redraw(lambda: self.spring_between(
            [wall_left.get_x(), y, 0], mass1.get_left(), amplitude=0.13
        ).set_stroke("#56D6C9", width=3))
        spring_middle = always_redraw(lambda: self.spring_between(
            mass1.get_right(), mass2.get_left(), amplitude=0.13
        ).set_stroke("#56D6C9", width=3))
        spring_right = always_redraw(lambda: self.spring_between(
            mass2.get_right(), [wall_right.get_x(), y, 0], amplitude=0.13
        ).set_stroke("#56D6C9", width=3))

        system = VGroup(rail, wall_left, wall_right, spring_left, spring_middle,
                        spring_right, mass1, mass2, label1, label2)

        self.play(FadeIn(title, shift=DOWN * 0.15), run_time=1.1)
        self.play(Create(accent), run_time=0.45)
        self.play(FadeIn(names))
        self.wait(0.25)
        self.play(Create(rail), Create(wall_left), Create(wall_right), run_time=0.55)
        self.play(Create(spring_left), Create(spring_middle), Create(spring_right),
                  FadeIn(mass1), FadeIn(mass2), FadeIn(label1), FadeIn(label2),
                  run_time=0.9)

        
        self.play(
            x1.animate.set_value(-2.15),
            x2.animate.set_value(1.05),
            run_time=1.05,
            rate_func=there_and_back,
        )
        self.play(
            x1.animate.set_value(-1.2),
            x2.animate.set_value(1.9),
            run_time=1.1,
            rate_func=there_and_back,
        )
        self.wait(1.5)


class InfiniteOscillatorChain(Scene):
    #infinite oscillator scene

    def spring_between(self, start, end, coils=5, amplitude=0.09):
        start = np.array(start)
        end = np.array(end)
        direction = end - start
        unit = direction / np.linalg.norm(direction)
        normal = np.array([-unit[1], unit[0], 0.0])
        points = [start]
        for i in range(1, coils * 2):
            t = i / (coils * 2)
            points.append(start + t * direction + (amplitude if i % 2 else -amplitude) * normal)
        points.append(end)
        return VMobject().set_points_as_corners(points)

    def construct(self):
        self.camera.background_color = "#0B1020"
        title = Text("The Infinite Chain", font="Segoe UI", weight=SEMIBOLD,
                     font_size=42, color="#F3F6FF").to_edge(UP, buff=0.35)
        accent = Line(LEFT * 0.14, RIGHT * 0.14, color="#56D6C9", stroke_width=4)
        accent.next_to(title, DOWN, buff=0.16)
        self.play(FadeIn(title, shift=DOWN * 0.12), Create(accent), run_time=0.8)

        phase = ValueTracker(0)
        count = 7
        spacing = 1.34
        y = 1.42
        half_w = 0.35

        def mass_x(i):
            base = (i - (count - 1) / 2) * spacing
            return base + 0.15 * np.sin(phase.get_value() - i * 0.58)

        masses = VGroup(*[
            always_redraw(lambda i=i: RoundedRectangle(
                width=0.72, height=0.62, corner_radius=0.1,
                stroke_color="#69A9FF", stroke_width=2,
                fill_color="#19345A", fill_opacity=1,
            ).move_to([mass_x(i), y, 0]))
            for i in range(count)
        ])
        springs = VGroup(*[
            always_redraw(lambda i=i: self.spring_between(
                [mass_x(i) + half_w, y, 0],
                [mass_x(i + 1) - half_w, y, 0],
            ).set_stroke("#56D6C9", width=2.4))
            for i in range(count - 1)
        ])
        left_tail = self.spring_between([-5.15, y, 0], [mass_x(0) - half_w, y, 0])
        right_tail = self.spring_between([mass_x(count - 1) + half_w, y, 0], [5.15, y, 0])
        left_tail.set_stroke("#56D6C9", width=2.4)
        right_tail.set_stroke("#56D6C9", width=2.4)
        continuation = VGroup(
            *[Dot([-5.43 + i * 0.14, y, 0], radius=0.035, color="#AAB6CA") for i in range(3)],
            *[Dot([5.15 + i * 0.14, y, 0], radius=0.035, color="#AAB6CA") for i in range(3)],
        )
        chain = VGroup(springs, left_tail, right_tail, masses, continuation)
        mass_labels = VGroup(*[
            always_redraw(lambda i=i: MathTex("m", color="#DCE9FF", font_size=24)
                          .move_to(masses[i].get_center()))
            for i in range(count)
        ])
        chain.add(mass_labels)
        self.play(Create(springs), Create(left_tail), Create(right_tail),
                  FadeIn(masses), FadeIn(mass_labels), FadeIn(continuation), run_time=1.1)
        self.play(phase.animate.set_value(4 * PI), run_time=2.1, rate_func=linear)
        self.wait(0.35)

        component = MathTex(
            r"m\ddot{x}_n = k\left(x_{n+1}-2x_n+x_{n-1}\right)",
            font_size=34, color="#F3F6FF",
        ).move_to([0, 0.15, 0])
        self.play(Write(component), run_time=0.8)

        matrix_eq = MathTex(
            r"\ddot{\mathbf{x}}=-\frac{k}{m}",
            r"\begin{bmatrix}\ddots & \ddots & \ddots & & \\  & -1 & 2 & -1 &  \\ & & \ddots & \ddots & \ddots\end{bmatrix}",
            r"\mathbf{x}",
            font_size=27,
        ).move_to([0, -1.35, 0])
        matrix_eq[0].set_color("#DCE9FF")
        matrix_eq[1].set_color("#56D6C9")
        matrix_eq[2].set_color("#DCE9FF")
        self.play(Write(matrix_eq), run_time=1.2)
        self.wait(1.1)

        self.play(FadeOut(component), FadeOut(matrix_eq), run_time=0.45)
        mode = MathTex(
            r"\mathbf{x}(t)=\mathbf{u}e^{i\omega t}",
            r"\quad\Longrightarrow\quad",
            r"\mathbf{A}\mathbf{u}=\lambda\mathbf{u}",
            font_size=33,
        ).move_to([0, 0.05, 0])
        mode[0].set_color("#DCE9FF")
        mode[1].set_color("#AAB6CA")
        mode[2].set_color("#56D6C9")
        eigenvalue = MathTex(
            r"\lambda=\frac{m\omega^2}{k}",
            r"\qquad A_{nn}=2,\quad A_{n,n\pm1}=-1",
            font_size=29,
        ).move_to([0, -1.05, 0])
        eigenvalue[0].set_color("#FFB86B")
        eigenvalue[1].set_color("#DCE9FF")
        self.play(Write(mode), run_time=0.9)
        self.play(FadeIn(eigenvalue, shift=UP * 0.15), run_time=0.7)

        plane_wave = MathTex(
            r"u_n=e^{iqna}",
            r"\quad\Longrightarrow\quad",
            r"\omega^2(q)=\frac{4k}{m}\sin^2\!\left(\frac{qa}{2}\right)",
            font_size=29,
        ).move_to([0, -2.15, 0])
        plane_wave[0].set_color("#DCE9FF")
        plane_wave[1].set_color("#AAB6CA")
        plane_wave[2].set_color("#FFB86B")
        self.play(Write(plane_wave), run_time=1.0)
        self.wait(1.7)
