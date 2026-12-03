from manim import *
import numpy as np

import practical_examples as practical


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
        self.camera.background_color = practical.BACKGROUND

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
            "Maddie Aitken, Imogen Bergonzi-Gould, Nima Sanei, Kitty Service",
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


class PresentationOutline(Scene):
    """Show the sections in the same order as the full presentation."""

    def construct(self):
        self.camera.background_color = practical.BACKGROUND
        title, accent = section_title("Presentation outline")
        rows = VGroup()
        for index, (label, _) in enumerate(PRESENTATION_SECTIONS, start=1):
            number = Text(f"{index:02d}", font="Segoe UI", weight=SEMIBOLD,
                          font_size=24, color="#56D6C9")
            topic = Text(label, font="Segoe UI", font_size=30, color="#F3F6FF")
            rows.add(VGroup(number, topic).arrange(RIGHT, buff=0.35))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to(DOWN * 0.08)

        self.play(FadeIn(title), Create(accent), run_time=0.7)
        self.play(LaggedStart(*(FadeIn(row, shift=RIGHT * 0.12) for row in rows),
                              lag_ratio=0.18), run_time=1.4)
        self.wait(3.0)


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
        self.camera.background_color = practical.BACKGROUND
        title = Text("The Infinite Chain", font="Segoe UI", weight=SEMIBOLD,
                     font_size=42, color="#F3F6FF").to_edge(UP, buff=0.35)
        accent = Line(LEFT * 0.14, RIGHT * 0.14, color="#56D6C9", stroke_width=4)
        accent.next_to(title, DOWN, buff=0.16)
        self.play(FadeIn(title, shift=DOWN * 0.12), Create(accent), run_time=0.8)

        phase = ValueTracker(0)
        count = 7
        spacing = 1.34
        y = 1.42
        mass_width = 0.72
        half_w = mass_width / 2

        def mass_x(i):
            base = (i - (count - 1) / 2) * spacing
            return base + 0.15 * np.sin(phase.get_value() - i * 0.58)

        masses = VGroup(*[
            always_redraw(lambda i=i: RoundedRectangle(
                width=mass_width, height=0.62, corner_radius=0.1,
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
            # The end springs connect to the next masses beyond the shown chain.
            for i in range(-1, count)
        ])
        continuation = always_redraw(lambda: VGroup(*[
            Dot([mass_x(neighbour) - direction * half_w + direction * j * 0.14, y, 0],
                radius=0.035, color="#AAB6CA")
            for neighbour, direction in [(-1, -1), (count, 1)]
            for j in range(1, 4)
        ]))
        mass_labels = VGroup(*[
            always_redraw(lambda i=i: MathTex("m", color="#DCE9FF", font_size=24)
                          .move_to(masses[i].get_center()))
            for i in range(count)
        ])
        self.play(Create(springs),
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


# Manim discovers scene classes defined in the file passed to its CLI.
class PracticalExamplesOverview(practical.PracticalExamplesOverview):
    pass


class MolecularVibrations(practical.MolecularVibrations):
    pass


class CO2NormalModes(practical.CO2NormalModes):
    pass


class InfraredAbsorption(practical.InfraredAbsorption):
    pass


class MethaneNormalModes(practical.MethaneNormalModes):
    pass


class MethaneGasDetection(practical.MethaneGasDetection):
    show_thank_you = False


class MechanicalElectricalCorrespondence(Scene):
    """Compare the equations and matching quantities in both systems."""

    def construct(self):
        self.camera.background_color = practical.BACKGROUND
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
        self.camera.background_color = practical.BACKGROUND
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
        self.camera.background_color = practical.BACKGROUND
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


def section_title(label):
    title = Text(label, font="Segoe UI", weight=SEMIBOLD, font_size=39, color="#F3F6FF")
    title.to_edge(UP, buff=0.35)
    accent = Line(LEFT * 0.18, RIGHT * 0.18, color="#56D6C9", stroke_width=4)
    accent.next_to(title, DOWN, buff=0.16)
    return VGroup(title, accent)


class TodaLatticePotential(Scene):
    """Introduce the Toda interaction and recover the harmonic chain."""

    def construct(self):
        self.camera.background_color = practical.BACKGROUND
        title, accent = section_title("The Toda lattice")
        hamiltonian = MathTex(
            r"H=",
            r"\sum_{j=1}^{N}\frac{p_j^2}{2m}",
            r"+",
            r"\sum_{j=1}^{N-1}\phi(q_{j+1}-q_j)",
            font_size=37, color="#F3F6FF",
        ).move_to(UP * 2.32)
        hamiltonian[1].set_color("#69A9FF")
        hamiltonian[3].set_color("#56D6C9")

        axes = Axes(
            x_range=[-2, 2, 1], y_range=[0, 4.5, 1],
            x_length=5.0, y_length=3.25, tips=False,
            axis_config={"color": "#8290A8", "stroke_width": 2},
        ).move_to([-3.55, -0.48, 0])
        x_label = MathTex("r", font_size=26, color="#AAB6CC")
        x_label.next_to(axes.x_axis.get_right(), RIGHT, buff=0.12)
        y_label = MathTex(r"\phi(r)-c", font_size=26, color="#AAB6CC")
        y_label.next_to(axes.y_axis.get_top(), UP, buff=0.14)
        graph_note = MathTex(
            r"\text{Shown for }a=b=1", font_size=22, color="#AAB6CC",
        ).next_to(axes, DOWN, buff=0.3)
        toda_curve = axes.plot(
            lambda r: np.exp(-r) - 1 + r, x_range=[-2, 2],
            color="#56D6C9", stroke_width=4,
        )
        harmonic_curve = DashedVMobject(
            axes.plot(lambda r: r**2 / 2, x_range=[-2, 2], color="#FFB86B",
                      stroke_width=3),
            num_dashes=28,
        )

        separation = MathTex(
            r"r=q_{j+1}-q_j", font_size=29, color="#AAB6CC",
        )
        potential = MathTex(
            r"\phi(r)=\frac{a}{b}e^{-br}+ar,\qquad ab>0",
            font_size=33, color="#56D6C9",
        )
        expansion = MathTex(
            r"\phi(r)=c+\frac{ab}{2}r^2-\frac{ab^2}{6}r^3+\cdots",
            font_size=31, color="#F3F6FF",
        )
        approximation = MathTex(
            r"\phi(r)\approx c+\frac{1}{2}kr^2,\qquad k=ab",
            font_size=31, color="#FFB86B",
        )
        small_motion = MathTex(
            r"c=\frac{a}{b},\qquad |br|\ll 1", font_size=27, color="#AAB6CC",
        )
        formulas = VGroup(separation, potential, expansion, approximation, small_motion)
        formulas.arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([3.05, -0.48, 0])
        takeaway = Text(
            "Small displacements recover Hooke's law. The nonlinear terms break superposition.",
            font="Segoe UI", font_size=21, color="#F3F6FF",
        ).to_edge(DOWN, buff=0.4)

        self.play(FadeIn(title), Create(accent), run_time=0.8)
        self.play(Write(hamiltonian), run_time=1.5)
        self.wait(0.7)
        self.play(FadeIn(separation), Write(potential), run_time=1.2)
        self.play(Create(axes), FadeIn(x_label, y_label, graph_note), run_time=0.8)
        self.play(Create(toda_curve), run_time=1.0)
        self.play(Write(expansion), run_time=1.4)
        self.wait(0.8)
        self.play(Write(approximation), FadeIn(small_motion), Create(harmonic_curve),
                  run_time=1.3)
        self.play(FadeIn(takeaway), run_time=0.6)
        self.wait(2.5)


class TodaLatticeEquations(Scene):
    """Show where the two exponential forces and the end terms come from."""

    def construct(self):
        self.camera.background_color = practical.BACKGROUND
        title, accent = section_title("Toda lattice equations of motion")
        positions = [np.array([x, 1.30, 0]) for x in [-2.8, 0, 2.8]]
        particles = VGroup(*[
            Dot(position, radius=0.16, color="#F3F6FF") for position in positions
        ])
        position_labels = VGroup(*[
            MathTex(label, font_size=27, color="#F3F6FF").next_to(dot, UP, buff=0.16)
            for label, dot in zip((r"q_{j-1}", r"q_j", r"q_{j+1}"), particles)
        ])
        left_bond = Line(particles[0].get_right(), particles[1].get_left(),
                         color="#69A9FF", stroke_width=4)
        right_bond = Line(particles[1].get_right(), particles[2].get_left(),
                          color="#FFB86B", stroke_width=4)
        bond_labels = VGroup(
            MathTex(r"r_{j-1}=q_j-q_{j-1}", font_size=25, color="#69A9FF")
            .next_to(left_bond, DOWN, buff=0.17),
            MathTex(r"r_j=q_{j+1}-q_j", font_size=25, color="#FFB86B")
            .next_to(right_bond, DOWN, buff=0.17),
        )
        units = MathTex(
            r"a=b=m=1,\qquad 2\le j\le N-1", font_size=27, color="#AAB6CC",
        ).move_to(UP * 2.40)
        position_eq = MathTex(
            r"\dot q_j=\frac{\partial H}{\partial p_j}=p_j",
            font_size=34, color="#F3F6FF",
        ).move_to(DOWN * 0.12)
        momentum_eq = MathTex(
            r"\dot p_j=-\frac{\partial H}{\partial q_j}=",
            r"\phi'(r_j)", r"-", r"\phi'(r_{j-1})",
            font_size=34, color="#F3F6FF",
        ).move_to(DOWN * 0.93)
        force_eq = MathTex(
            r"\dot p_j=", r"e^{-r_{j-1}}", r"-", r"e^{-r_j}",
            font_size=37, color="#F3F6FF",
        ).move_to(DOWN * 1.80)
        momentum_eq[1].set_color("#FFB86B")
        momentum_eq[3].set_color("#69A9FF")
        force_eq[1].set_color("#69A9FF")
        force_eq[3].set_color("#FFB86B")
        force_note = MathTex(
            r"\phi'(r)=1-e^{-r}", font_size=28, color="#AAB6CC",
        ).move_to(DOWN * 2.65)

        boundary_heading = Text(
            "The linear term becomes an endpoint term",
            font="Segoe UI", font_size=28, color="#F3F6FF",
        ).move_to(UP * 0.02)
        telescoping = MathTex(
            r"\sum_{j=1}^{N-1}r_j=q_N-q_1", font_size=39, color="#FFB86B",
        ).move_to(DOWN * 0.83)
        open_hamiltonian = MathTex(
            r"H_{\mathrm{open}}=H-(q_N-q_1)"
            r"=\sum_{j=1}^{N}\frac{p_j^2}{2}+\sum_{j=1}^{N-1}e^{-r_j}",
            font_size=36, color="#56D6C9",
        ).move_to(DOWN * 1.84)
        boundary_note = Text(
            "Removing this term changes the endpoint forces only.",
            font="Segoe UI", font_size=23, color="#AAB6CC",
        ).move_to(DOWN * 2.77)

        self.play(FadeIn(title), Create(accent), FadeIn(units), run_time=0.8)
        self.play(Create(left_bond), Create(right_bond), FadeIn(particles, position_labels),
                  run_time=0.8)
        self.play(FadeIn(bond_labels), Write(position_eq), run_time=1.0)
        self.play(Write(momentum_eq), FadeIn(force_note), run_time=1.2)
        self.play(Write(force_eq), run_time=0.9)
        self.wait(2.1)
        self.play(FadeOut(position_eq, momentum_eq, force_eq, force_note), run_time=0.4)
        self.play(FadeIn(boundary_heading), Write(telescoping), run_time=1.0)
        self.play(Write(open_hamiltonian), run_time=1.5)
        self.play(FadeIn(boundary_note), run_time=0.5)
        self.wait(2.5)

        self.play(FadeOut(particles, position_labels, left_bond, right_bond, bond_labels,
                          units, boundary_heading, telescoping, open_hamiltonian, boundary_note),
                  run_time=0.5)
        self.show_soliton_collision()

    def show_soliton_collision(self):
        heading = Text("Two solitons on an infinite Toda chain", font="Segoe UI",
                       font_size=28, color="#F3F6FF").move_to(UP * 2.45)
        axes = Axes(
            x_range=[-17, 17, 4], y_range=[0, 1.35, 0.3],
            x_length=10.6, y_length=2.75, tips=False,
            axis_config={"color": "#526078", "stroke_width": 2},
        ).move_to(UP * 0.18)
        x_label = MathTex(r"\text{Bond index }j", font_size=25, color="#AAB6CC")
        x_label.next_to(axes.x_axis, DOWN, buff=0.17)
        force_label = MathTex(
            r"\text{Excess bond force}\quad e^{-r_j}-1",
            font_size=25, color="#AAB6CC",
        ).next_to(axes.y_axis, UP, buff=0.12)

        # The exact two-soliton tau function is a 2 x 2 determinant.
        # Opposite signs of z select right- and left-moving pulses.
        k_right, k_left = 0.80, 0.53
        z_right, z_left = np.exp(-k_right), -np.exp(-k_left)
        log_interaction = 2 * np.log((z_right - z_left) / (1 - z_right * z_left))
        samples = np.linspace(-17, 17, 171)
        time = ValueTracker(-11)

        def log_tau(j, t):
            right = -2 * k_right * j + 2 * np.sinh(k_right) * t - log_interaction / 2
            left = -2 * k_left * j - 2 * np.sinh(k_left) * t - log_interaction / 2
            return np.logaddexp(np.logaddexp(0, right),
                                np.logaddexp(left, right + left + log_interaction))

        curve = VMobject().set_stroke("#56D6C9", width=3.4)
        sites = VGroup(*[Dot(radius=0.031, color="#A5EBE4") for _ in samples[::5]])

        def update_profile(profile):
            t = time.get_value()
            force = np.expm1(log_tau(samples + 1, t) + log_tau(samples - 1, t)
                             - 2 * log_tau(samples, t))
            points = axes.c2p(samples, force).T
            line, markers = profile
            line.set_points_as_corners(points)
            for marker, point in zip(markers, points[::5]):
                marker.move_to(point)

        profile = VGroup(curve, sites)
        update_profile(profile)
        approach, collision, separate = [
            Text(label, font="Segoe UI", font_size=23, color="#FFB86B").move_to(DOWN * 2.04)
            for label in ("Approaching", "Interacting", "Continuing in opposite directions")
        ]
        takeaway = Text(
            "The pulses recover their shape and speed, with a shift in position.",
            font="Segoe UI", font_size=22, color="#AAB6CC",
        ).to_edge(DOWN, buff=0.43)

        self.play(FadeIn(heading, force_label, x_label), Create(axes),
                  FadeIn(profile, approach), run_time=0.8)
        profile.add_updater(update_profile)
        self.play(time.animate.set_value(-2), rate_func=linear, run_time=2.1)
        self.play(ReplacementTransform(approach, collision), run_time=0.25)
        self.play(time.animate.set_value(2), rate_func=linear, run_time=1.6)
        self.play(ReplacementTransform(collision, separate), run_time=0.25)
        self.play(time.animate.set_value(11), FadeIn(takeaway), rate_func=linear, run_time=2.1)
        profile.clear_updaters()
        self.wait(1.7)


class TodaLatticeLaxPair(Scene):
    """Connect the finite open Toda chain to its conserved traces."""

    def construct(self):
        self.camera.background_color = practical.BACKGROUND
        title, accent = section_title("The Lax pair and conserved quantities")
        variables = MathTex(
            r"s_j=e^{-r_j/2}\quad(1\le j<N),\qquad s_0=s_N=0",
            font_size=30, color="#AAB6CC",
        ).move_to(UP * 2.50)
        lax_matrix = MathTex(
            r"L=\begin{bmatrix}"
            r"p_1&s_1&0&\cdots&0\\"
            r"s_1&p_2&s_2&\ddots&\vdots\\"
            r"0&s_2&\ddots&\ddots&0\\"
            r"\vdots&\ddots&\ddots&p_{N-1}&s_{N-1}\\"
            r"0&\cdots&0&s_{N-1}&p_N"
            r"\end{bmatrix}",
            font_size=27, color="#69A9FF",
        ).move_to([-3.40, 0.96, 0])
        generator_matrix = MathTex(
            r"M=\frac12\begin{bmatrix}"
            r"0&s_1&0&\cdots&0\\"
            r"-s_1&0&s_2&\ddots&\vdots\\"
            r"0&-s_2&\ddots&\ddots&0\\"
            r"\vdots&\ddots&\ddots&0&s_{N-1}\\"
            r"0&\cdots&0&-s_{N-1}&0"
            r"\end{bmatrix}",
            font_size=27, color="#FFB86B",
        ).move_to([3.40, 0.96, 0])
        lax_eq = MathTex(
            r"\dot L=[L,M]=LM-ML", font_size=38, color="#56D6C9",
        ).move_to(DOWN * 0.77)
        entries = MathTex(
            r"\dot p_j=s_{j-1}^2-s_j^2,\qquad"
            r"\dot s_j=\tfrac12s_j(p_j-p_{j+1})",
            font_size=31, color="#F3F6FF",
        ).move_to(DOWN * 1.67)
        entries_label = Text(
            "The diagonal and neighbouring entries give the open chain equations.",
            font="Segoe UI", font_size=22, color="#AAB6CC",
        ).move_to(DOWN * 2.40)

        invariant = MathTex(
            r"Q_j=\frac{1}{j}\operatorname{tr}(L^j),\qquad j=1,\ldots,N",
            font_size=39, color="#69A9FF",
        ).move_to(UP * 1.50)
        trace_derivative = MathTex(
            r"\dot Q_j=\operatorname{tr}(L^{j-1}\dot L)",
            font_size=36, color="#F3F6FF",
        ).move_to(UP * 0.54)
        trace_cancellation = MathTex(
            r"=\operatorname{tr}(L^jM)-\operatorname{tr}(L^{j-1}ML)=0",
            font_size=36, color="#F3F6FF",
        ).next_to(trace_derivative, DOWN, buff=0.28)
        trace_note = Text(
            "Cycling the factors inside the trace makes the two terms equal.",
            font="Segoe UI", font_size=22, color="#AAB6CC",
        ).next_to(trace_cancellation, DOWN, buff=0.28)
        energy = MathTex(
            r"Q_2=\tfrac12\operatorname{tr}(L^2)=H_{\mathrm{open}}",
            font_size=36, color="#FFB86B",
        ).move_to(DOWN * 1.72)
        conclusion = VGroup(
            Text("The eigenvalues of L stay fixed as the particles move.",
                 font="Segoe UI", font_size=24, color="#56D6C9"),
            Text("These conserved quantities are central to Toda integrability.",
                 font="Segoe UI", font_size=21, color="#AAB6CC"),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.48)

        self.play(FadeIn(title), Create(accent), FadeIn(variables), run_time=0.8)
        self.play(Write(lax_matrix), Write(generator_matrix), run_time=1.5)
        self.play(Write(lax_eq), run_time=0.9)
        self.play(Write(entries), FadeIn(entries_label), run_time=1.3)
        self.wait(2.2)
        self.play(FadeOut(variables, lax_matrix, generator_matrix, entries, entries_label),
                  lax_eq.animate.move_to(UP * 2.42), run_time=0.7)
        self.play(Write(invariant), run_time=1.0)
        self.play(Write(trace_derivative), run_time=0.9)
        self.play(Write(trace_cancellation), FadeIn(trace_note), run_time=1.3)
        self.wait(0.9)
        self.play(Write(energy), FadeIn(conclusion), run_time=1.3)
        self.wait(2.8)


class PhaseSpaceAndInvariantTori(Scene):
    """Build a torus from two phase circles and compare two frequency ratios."""

    def construct(self):
        self.camera.background_color = practical.BACKGROUND
        title, accent = section_title("Phase space and invariant tori")
        energy = MathTex(
            r"H=E_1+E_2,\qquad E_i=\frac12(P_i^2+\omega_i^2Q_i^2)>0,\quad i=1,2",
            font_size=35, color="#F3F6FF",
        ).move_to(UP * 2.49)
        time = ValueTracker(0)
        diagrams = VGroup()
        labels = VGroup()
        markers = VGroup()
        for index, (x, radius, rate, color) in enumerate(
            [(-2.70, 0.94, 1, "#69A9FF"), (2.70, 1.10, np.sqrt(2), "#FFB86B")],
            start=1,
        ):
            center = np.array([x, 0.05, 0])
            horizontal = Line(center + LEFT * 1.43, center + RIGHT * 1.43,
                              color="#526078", stroke_width=2)
            vertical = Line(center + DOWN * 1.35, center + UP * 1.35,
                            color="#526078", stroke_width=2)
            circle = Circle(radius=radius, color=color, stroke_width=3).move_to(center)
            x_label = MathTex(rf"\omega_{index}Q_{index}", font_size=23, color="#AAB6CC")
            x_label.next_to(horizontal.get_end(), RIGHT, buff=0.10)
            y_label = MathTex(rf"P_{index}", font_size=23, color="#AAB6CC")
            y_label.next_to(vertical.get_end(), UP, buff=0.10)
            mode_label = Text(f"Normal mode {index}", font="Segoe UI", font_size=24,
                              color=color).move_to([x, -1.76, 0])
            marker = Dot(center + RIGHT * radius, radius=0.085, color=color)
            marker.add_updater(
                lambda dot, origin=center, r=radius, omega=rate: dot.move_to(
                    origin + r * np.array([
                        np.cos(omega * time.get_value()),
                        -np.sin(omega * time.get_value()),
                        0,
                    ])
                )
            )
            diagrams.add(VGroup(horizontal, vertical, circle))
            labels.add(VGroup(x_label, y_label, mode_label))
            markers.add(marker)
        phase_note = Text(
            "Each mode has a fixed energy and moves around its own phase circle.",
            font="Segoe UI", font_size=23, color="#F3F6FF",
        ).move_to(DOWN * 2.38)
        phase_variables = VGroup(
            MathTex(
                r"Q_i:\ \text{modal displacement}\qquad P_i:\ \text{modal momentum}",
                font_size=25, color="#AAB6CC",
            ),
            MathTex(
                r"\omega_i:\ \text{angular frequency}\qquad E_i:\ \text{mode energy}"
                r"\qquad H:\ \text{total energy}",
                font_size=25, color="#AAB6CC",
            ),
        ).arrange(DOWN, buff=0.13).to_edge(DOWN, buff=0.35)

        self.play(FadeIn(title), Create(accent), Write(energy), run_time=1.0)
        self.play(Create(diagrams), FadeIn(labels, markers, phase_variables), run_time=0.9)
        self.play(time.animate.set_value(TAU), FadeIn(phase_note), rate_func=linear, run_time=2.6)
        self.wait(0.65)
        for marker in markers:
            marker.clear_updaters()
        self.play(FadeOut(energy, diagrams, labels, markers, phase_note, phase_variables),
                  run_time=0.55)
        self.show_torus_comparison()

    @staticmethod
    def torus_point(theta_1, theta_2):
        # Orthographic view of the torus parametrised by its two phase angles.
        tilt = 0.54
        tube_radius = 0.51
        radius = 1.42 + tube_radius * np.cos(theta_2)
        return np.array([
            radius * np.cos(theta_1),
            tilt * radius * np.sin(theta_1) + np.sqrt(1 - tilt**2) * tube_radius * np.sin(theta_2),
            0,
        ])

    def show_torus_comparison(self):
        formulas = MathTex(
            r"S^1\times S^1\cong\mathbb{T}^2"
            r"\qquad I_i=\frac{E_i}{\omega_i},\quad\dot I_i=0"
            r"\qquad\theta_i(t)=\theta_i(0)+\omega_i t",
            font_size=31, color="#F3F6FF",
        ).move_to(UP * 2.47)
        torus_variables = MathTex(
            r"I_i:\ \text{action}\qquad"
            r"\theta_i:\ \text{phase angle}\qquad t:\ \text{time}",
            font_size=25, color="#AAB6CC",
        ).next_to(formulas, DOWN, buff=0.18)

        mesh = VGroup()
        for angle in np.linspace(0, TAU, 10, endpoint=False):
            mesh.add(
                ParametricFunction(lambda u, v=angle: self.torus_point(u, v),
                                   t_range=[0, TAU, 0.08], color="#47556B", stroke_width=1.1),
                ParametricFunction(lambda v, u=angle: self.torus_point(u, v),
                                   t_range=[0, TAU, 0.08], color="#47556B", stroke_width=1.1),
            )

        time = ValueTracker(0)
        end_time = 2 * TAU  # Time measured in units of 1 / omega_1.
        meshes = VGroup()
        headers = VGroup()
        starts = VGroup()
        tracks = VGroup()
        particles = VGroup()
        outcomes = VGroup()
        examples = [
            (-3.22, "Rational", r"\frac{3}{2}", 1.5, "#56D6C9", "Returns to its starting point"),
            (3.22, "Irrational", r"\sqrt{2}", np.sqrt(2), "#FFB86B", "Keeps winding without closing"),
        ]
        for x, name, ratio_tex, ratio, color, outcome in examples:
            origin = np.array([x, -0.56, 0])
            meshes.add(mesh.copy().shift(origin))
            headers.add(MathTex(
                rf"\text{{{name}}}\qquad\frac{{\omega_2}}{{\omega_1}}={ratio_tex}",
                font_size=31, color=color,
            ).move_to([x, 1.13, 0]))
            path = ParametricFunction(
                lambda t, c=origin, r=ratio: c + self.torus_point(t, r * t),
                t_range=[0, end_time, end_time / 320], color=color, stroke_width=3,
            )
            start = path.get_start()
            starts.add(Circle(radius=0.125, color="#F3F6FF", stroke_width=1.8)
                       .move_to(start).set_z_index(2))
            trace = path.copy().pointwise_become_partial(path, 0, 0)
            trace.add_updater(
                lambda mob, full_path=path: mob.pointwise_become_partial(
                    full_path, 0, time.get_value() / end_time
                )
            )
            tracks.add(trace)
            particle = Dot(start, radius=0.077, color=color).set_z_index(3)
            particle.add_updater(
                lambda dot, c=origin, r=ratio: dot.move_to(
                    c + self.torus_point(time.get_value(), r * time.get_value())
                )
            )
            particles.add(particle)
            outcomes.add(Text(outcome, font="Segoe UI", font_size=23, color=color)
                            .move_to([x, -2.23, 0]))

        clock_note = MathTex(
            r"\text{Same elapsed time:}\quad t=\frac{4\pi}{\omega_1}"
            r"\qquad\text{White rings mark the starting points.}",
            font_size=25, color="#AAB6CC",
        ).to_edge(DOWN, buff=0.48)

        self.play(Write(formulas), FadeIn(torus_variables), run_time=1.15)
        self.play(FadeIn(meshes, headers, starts), run_time=0.8)
        self.add(tracks, particles)
        self.play(time.animate.set_value(end_time), rate_func=linear, run_time=5.0)
        tracks.clear_updaters()
        particles.clear_updaters()
        self.play(FadeIn(outcomes, clock_note), run_time=0.65)
        self.wait(2.65)


class PresentationConclusion(Scene):
    """Return to the links between the main topics and the practical example."""

    def construct(self):
        self.camera.background_color = practical.BACKGROUND
        title, accent = section_title("Conclusion")
        points = [
            ("Practical applications", "Molecular normal modes give characteristic absorption bands."),
            ("Toda lattice", "The harmonic chain is its small displacement limit."),
            ("Mechanical similarities", "Springs and RLC circuits share the same oscillator equations."),
            ("Phase space", "Conserved mode energies confine the motion to invariant tori."),
        ]
        summary = VGroup(*[
            VGroup(
                Text(topic, font="Segoe UI", weight=SEMIBOLD, font_size=24, color="#56D6C9"),
                Text(detail, font="Segoe UI", font_size=22, color="#F3F6FF"),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.09)
            for topic, detail in points
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.30).move_to(UP * 0.14)
        thanks, thanks_accent = section_title("Thank you!")
        reference_heading = Text(
            "Toda lattice references", font="Segoe UI", weight=SEMIBOLD,
            font_size=27, color="#F3F6FF",
        ).move_to(UP * 2.08)
        sources = [
            (
                "Gerald Teschl. <i>The Toda Lattice.</i>",
                ("University of Vienna.",),
                "https://www.mat.univie.ac.at/~gerald/ftp/book-jac/toda.html",
            ),
            (
                "Morikazu Toda (1989). <i>Theory of Nonlinear Lattices.</i>",
                (
                    "2nd ed., Springer, Berlin and Heidelberg.",
                    "Springer Series in Solid-State Sciences, vol. 20.",
                ),
                "https://doi.org/10.1007/978-3-642-83219-2",
            ),
        ]
        references = VGroup(*[
            VGroup(
                MarkupText(citation, font="Segoe UI", font_size=28, color="#F3F6FF"),
                *(Text(detail, font="Segoe UI", font_size=22, color="#AAB6CC")
                  for detail in details),
                Text(url, font="Segoe UI", font_size=22, color="#56D6C9"),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
            for citation, details, url in sources
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.54).move_to(DOWN * 0.40)

        self.play(FadeIn(title), Create(accent), run_time=0.8)
        self.play(LaggedStart(*(FadeIn(row, shift=UP * 0.1) for row in summary),
                              lag_ratio=0.25), run_time=2.0)
        self.wait(2.6)
        self.play(FadeOut(title, accent, summary),
                  FadeIn(thanks, thanks_accent, reference_heading, references), run_time=0.8)
        self.wait(6.0)


def combine_presentation(scene_names, args):
    import argparse
    from pathlib import Path
    import shutil
    import subprocess
    from tempfile import TemporaryDirectory

    project = Path(__file__).resolve().parent
    default_clips = project / "media" / "videos" / Path(__file__).stem / "480p15"
    parser = argparse.ArgumentParser(description="Join the rendered presentation clips with FFmpeg.")
    parser.add_argument("--clips", type=Path, default=default_clips,
                        help="Manim video directory for one render quality")
    parser.add_argument("--output", type=Path, default=project / "coupled_oscillators_presentation.mp4",
                        help="Path for the joined MP4")
    parser.add_argument("--overwrite", action="store_true", help="Replace an existing output")
    options = parser.parse_args(args)

    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg is None:
        parser.error("FFmpeg was not found on PATH.")
    clips = [options.clips.resolve() / f"{scene}.mp4" for scene in scene_names]
    missing = [clip.name for clip in clips if not clip.is_file()]
    if missing:
        parser.error(f"Missing clips in {options.clips}: {', '.join(missing)}")
    output = options.output.resolve()
    if output in clips:
        parser.error("Choose an output path separate from the source clips.")

    with TemporaryDirectory(prefix="manim-presentation-") as scratch:
        concat_list = Path(scratch) / "presentation.ffconcat"
        lines = ["ffconcat version 1.0"]
        for clip in clips:
            path = clip.as_posix().replace("'", r"'\''")
            lines.append(f"file '{path}'")
        concat_list.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return subprocess.call([
            ffmpeg, "-hide_banner", "-loglevel", "error",
            "-y" if options.overwrite else "-n",
            "-f", "concat", "-safe", "0", "-i", str(concat_list),
            "-c", "copy", "-movflags", "+faststart", str(output),
        ])


PRESENTATION_SECTIONS = (
    ("Introduction", (InfiniteOscillatorChain,)),
    ("Practical examples", (
        PracticalExamplesOverview, MolecularVibrations, CO2NormalModes,
        InfraredAbsorption, MethaneNormalModes, MethaneGasDetection,
    )),
    ("Mechanical similarities", (
        MechanicalElectricalCorrespondence, CoupledRLCChain, MatrixEquationsAndNormalModes,
    )),
    ("Phase space and invariant tori", (PhaseSpaceAndInvariantTori,)),
    ("Toda lattice", (TodaLatticePotential, TodaLatticeEquations, TodaLatticeLaxPair)),
    ("Conclusion", (PresentationConclusion,)),
)


if __name__ == "__main__":
    import subprocess
    import sys

    scene_names = [FirstSlide.__name__, PresentationOutline.__name__]
    scene_names.extend(scene.__name__ for _, scenes in PRESENTATION_SECTIONS for scene in scenes)
    if sys.argv[1:2] == ["--combine"]:
        raise SystemExit(combine_presentation(scene_names, sys.argv[2:]))
    command = [sys.executable, "-B", "-m", "manim", *sys.argv[1:], __file__, *scene_names]
    raise SystemExit(subprocess.call(command))
