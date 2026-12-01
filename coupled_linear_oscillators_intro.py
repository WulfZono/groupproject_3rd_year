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
        self.camera.background_color = "#020202"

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
        self.camera.background_color = "#080808"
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


class MechanicalElectricalCorrespondence(Scene):
    """Compare the equations and matching quantities in both systems."""

    def construct(self):
        self.camera.background_color = "#080808"
        title = Text("Mechanical and electrical oscillators", font="Segoe UI",
                     weight=SEMIBOLD, font_size=38, color="#F3F6FF")
        title.to_edge(UP, buff=0.35)
        accent = Line(LEFT * 0.18, RIGHT * 0.18, color="#56D6C9", stroke_width=4)
        accent.next_to(title, DOWN, buff=0.16)

        mechanical_label = Text("Mechanical", font="Segoe UI", font_size=27,
                                 color="#69A9FF")
        electrical_label = Text("Electrical (RLC)", font="Segoe UI", font_size=27,
                                color="#FFB86B")
        mechanical_label.move_to([-3.1, 1.35, 0])
        electrical_label.move_to([3.1, 1.35, 0])

        mechanical_eq = MathTex(
            r"m\ddot{x}+d\dot{x}+kx=F(t)", font_size=37, color="#F3F6FF"
        ).move_to([-3.1, 0.55, 0])
        electrical_eq = MathTex(
            r"L\ddot{q}+R\dot{q}+\frac{1}{C}q=V(t)",
            font_size=37, color="#F3F6FF",
        ).move_to([3.1, 0.55, 0])
        # The prose equation uses k for the electrical damping term, but the
        # correspondence table identifies that quantity as resistance R.

        caption = Text("Same mathematical structure, different physical quantities",
                       font="Segoe UI", font_size=23, color="#AAB6CC")
        caption.move_to([0, -0.12, 0])

        pairs = [
            (r"m", r"L", "inertia / inductance"),
            (r"d", r"R", "damping / resistance"),
            (r"k", r"C^{-1}", "stiffness / inverse capacitance"),
            (r"x,\;\dot{x}", r"q,\;\dot{q}", "displacement, velocity / charge, current"),
            (r"F(t)", r"V(t)", "applied force / applied voltage"),
        ]
        rows = VGroup()
        for i, (left, right, meaning) in enumerate(pairs):
            y = -0.85 - i * 0.48
            lhs = MathTex(left, font_size=27, color="#69A9FF").move_to([-3.4, y, 0])
            arrow = MathTex(r"\longleftrightarrow", font_size=24,
                            color="#AAB6CC").move_to([0, y, 0])
            rhs = MathTex(right, font_size=27, color="#FFB86B").move_to([3.4, y, 0])
            note = Text(meaning, font="Segoe UI", font_size=17, color="#AAB6CC")
            note.move_to([0, y - 0.22, 0])
            rows.add(VGroup(lhs, arrow, rhs, note))

        self.play(FadeIn(title, shift=DOWN * 0.1), Create(accent), run_time=0.8)
        self.play(FadeIn(mechanical_label), FadeIn(electrical_label))
        self.play(Write(mechanical_eq), Write(electrical_eq), run_time=1.0)
        self.play(FadeIn(caption, shift=UP * 0.1), run_time=0.5)
        self.wait(0.4)
        self.play(LaggedStart(*[FadeIn(row, shift=UP * 0.08) for row in rows],
                              lag_ratio=0.12), run_time=1.4)
        self.wait(1.5)


class MatrixEquationsAndNormalModes(Scene):
    """Show how both matrix systems lead to an eigenvalue problem."""

    def construct(self):
        self.camera.background_color = "#080808"
        title = Text("Matrix equations and normal modes", font="Segoe UI",
                     weight=SEMIBOLD, font_size=38, color="#F3F6FF")
        title.to_edge(UP, buff=0.35)
        accent = Line(LEFT * 0.18, RIGHT * 0.18, color="#56D6C9", stroke_width=4)
        accent.next_to(title, DOWN, buff=0.16)

        mech_heading = Text("Mechanical system", font="Segoe UI", font_size=25,
                            color="#69A9FF").move_to([-3.2, 1.55, 0])
        elec_heading = Text("Electrical system", font="Segoe UI", font_size=25,
                            color="#FFB86B").move_to([3.2, 1.55, 0])
        mech_eq = MathTex(
            r"M\mathbf{\ddot{x}}+K\mathbf{x}=0", font_size=37,
            color="#F3F6FF",
        ).move_to([-3.2, 0.8, 0])
        elec_eq = MathTex(
            r"L\mathbf{\ddot{q}}+C^{-1}\mathbf{q}=0", font_size=37,
            color="#F3F6FF",
        ).move_to([3.2, 0.8, 0])
        note = MathTex(r"\text{Assume a harmonic motion: each coordinate varies as } e^{i \omega t}",
                     font_size=21, color="#AAB6CC")
        note.move_to([0, -0.05, 0])
        ansatz = MathTex(
            r"\mathbf{x}(t)=\mathbf{u}e^{i\omega t}",
            r"\qquad",
            r"\mathbf{q}(t)=\mathbf{v}e^{i\omega t}",
            font_size=31,
        ).move_to([0, -0.62, 0])
        ansatz[0].set_color("#69A9FF")
        ansatz[2].set_color("#FFB86B")

        mech_eigen = MathTex(
            r"K\mathbf{u}=\omega^2M\mathbf{u}", font_size=33,
            color="#69A9FF",
        ).move_to([-3.2, -1.55, 0])
        elec_eigen = MathTex(
            r"C^{-1}\mathbf{v}=\omega^2L\mathbf{v}", font_size=33,
            color="#FFB86B",
        ).move_to([3.2, -1.55, 0])
        footer = Text("Eigenvectors give normal modes; eigenvalues determine natural frequencies.",
                      font="Segoe UI", font_size=20, color="#AAB6CC")
        footer.to_edge(DOWN, buff=0.38)

        self.play(FadeIn(title, shift=DOWN * 0.1), Create(accent), run_time=0.8)
        self.play(FadeIn(mech_heading), FadeIn(elec_heading))
        self.play(Write(mech_eq), Write(elec_eq), run_time=0.9)
        self.play(FadeIn(note), FadeIn(ansatz), run_time=0.7)
        self.wait(0.4)
        self.play(Write(mech_eigen), Write(elec_eigen), run_time=1.0)
        self.play(FadeIn(footer, shift=UP * 0.1), run_time=0.6)
        self.wait(1.6)


class CoupledRLCChain(Scene):
    """Illustrate a nearest-neighbour chain of RLC loops."""

    def resistor(self, left, right, y, label, color):
        points = [np.array([left, y, 0])]
        count = 8
        for i in range(1, count):
            x = left + (right - left) * i / count
            offset = 0.14 if i % 2 else -0.14
            points.append(np.array([x, y + offset, 0]))
        points.append(np.array([right, y, 0]))
        symbol = VMobject().set_points_as_corners(points)
        symbol.set_stroke(color, width=3)
        name = MathTex(label, font_size=20, color=color)
        name.next_to(symbol, UP, buff=0.08)
        return VGroup(symbol, name)

    def inductor(self, left, right, y, label, color):
        # Four semicircular arcs form the conventional coil symbol.
        coil = VGroup()
        width = (right - left) / 4
        for i in range(4):
            arc = Arc(radius=width / 2, start_angle=PI, angle=PI)
            arc.stretch_to_fit_width(width)
            arc.stretch_to_fit_height(0.34)
            arc.move_to([left + (i + 0.5) * width, y, 0])
            coil.add(arc)
        coil.set_stroke(color, width=3)
        name = MathTex(label, font_size=20, color=color)
        name.next_to(coil, DOWN, buff=0.06)
        return VGroup(coil, name)

    def circuit_loop(self, center_x, index):
        left, right = center_x - 1.15, center_x + 1.15
        top, bottom = 1.72, 0.15
        wire_color = "#AAB6CC"
        component_color = "#56D6C9"
        label_color = "#F3F6FF"

        # Top branch with a resistor symbol.
        resistor_left, resistor_right = center_x - 0.42, center_x + 0.42
        wires = VGroup(
            Line([left, top, 0], [resistor_left, top, 0], color=wire_color, stroke_width=2.5),
            Line([resistor_right, top, 0], [right, top, 0], color=wire_color, stroke_width=2.5),
            Line([left, top, 0], [left, bottom, 0], color=wire_color, stroke_width=2.5),
        )
        resistor = self.resistor(resistor_left, resistor_right, top,
                                 rf"R_{index}", "#69A9FF")

        # Right branch with a two-plate capacitor.
        cap_y_top, cap_y_bottom = 0.88, 0.56
        capacitor = VGroup(
            Line([right, top, 0], [right, cap_y_top, 0], color=wire_color, stroke_width=2.5),
            Line([right - 0.24, cap_y_top, 0], [right + 0.24, cap_y_top, 0],
                 color="#FFB86B", stroke_width=3.2),
            Line([right - 0.24, cap_y_bottom, 0], [right + 0.24, cap_y_bottom, 0],
                 color="#FFB86B", stroke_width=3.2),
            Line([right, cap_y_bottom, 0], [right, bottom, 0], color=wire_color, stroke_width=2.5),
        )
        cap_label = MathTex(rf"C_{index}", font_size=20, color="#FFB86B")
        cap_label.next_to(capacitor, RIGHT, buff=0.08)
        capacitor.add(cap_label)

        # Bottom branch with an inductor coil.
        coil_left, coil_right = center_x - 0.48, center_x + 0.48
        inductor_group = self.inductor(coil_left, coil_right, bottom,
                                      rf"L_{index}", component_color)
        wires.add(
            Line([right, bottom, 0], [coil_right, bottom, 0], color=wire_color, stroke_width=2.5),
            Line([coil_left, bottom, 0], [left, bottom, 0], color=wire_color, stroke_width=2.5),
        )
        loop_label = MathTex(rf"q_{index}(t),\quad i_{index}=\dot q_{index}",
                             font_size=19, color=label_color)
        loop_label.move_to([center_x, 2.18, 0])

        return VGroup(wires, resistor, capacitor, inductor_group, loop_label)

    def construct(self):
        self.camera.background_color = "#080808"
        title = Text("A chain of coupled RLC circuits", font="Segoe UI",
                     weight=SEMIBOLD, font_size=38, color="#F3F6FF")
        title.to_edge(UP, buff=0.35)
        accent = Line(LEFT * 0.18, RIGHT * 0.18, color="#56D6C9", stroke_width=4)
        accent.next_to(title, DOWN, buff=0.16)

        loops = VGroup(*[
            self.circuit_loop(center_x, index)
            for index, center_x in enumerate([-3.7, 0, 3.7], start=1)
        ])

        coupling_arrows = VGroup()
        coupling_labels = VGroup()
        for index, x in enumerate([-1.85, 1.85], start=1):
            arrow = DoubleArrow(
                [x - 0.32, -0.34, 0], [x + 0.32, -0.34, 0],
                buff=0, color="#FFB86B", stroke_width=2.2, tip_length=0.1,
            )
            coupling_arrows.add(arrow)
            coupling_labels.add(MathTex(rf"M_{{{index},{index + 1}}}",
                                        font_size=18, color="#FFB86B")
                                .next_to(arrow, DOWN, buff=0.04))

        coupling_note = Text("Neighbouring inductors are coupled by mutual inductance",
                             font="Segoe UI", font_size=22, color="#AAB6CC")
        coupling_note.move_to([0, -0.9, 0])
        equation_label = Text("For an interior loop n (no applied source):",
                              font="Segoe UI", font_size=21, color="#F3F6FF")
        equation_label.move_to([0, -1.48, 0])
        equation = MathTex(
            r"M\ddot q_{n-1}+L\ddot q_n+M\ddot q_{n+1}"
            r"+R\dot q_n+\frac{1}{C}q_n=0",
            font_size=34, color="#F3F6FF",
        ).move_to([0, -2.18, 0])
        explanation = Text(
            "The current in adjacent loops induces a voltage through the mutual inductance.",
            font="Segoe UI", font_size=19, color="#AAB6CC",
        ).to_edge(DOWN, buff=0.32)

        self.play(FadeIn(title, shift=DOWN * 0.1), Create(accent), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(loop, shift=UP * 0.12) for loop in loops],
                              lag_ratio=0.2), run_time=1.0)
        self.play(Create(coupling_arrows), FadeIn(coupling_labels), run_time=0.7)
        self.play(FadeIn(coupling_note), run_time=0.5)
        self.play(FadeIn(equation_label), Write(equation), run_time=1.1)
        self.play(FadeIn(explanation, shift=UP * 0.1), run_time=0.5)
        self.wait(1.7)
