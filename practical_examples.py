"""Manim scenes for the practical examples report and its Beamer slides."""

from pathlib import Path

from manim import *
import numpy as np


BACKGROUND = "#080808"
FOREGROUND = "#F3F6FF"
MUTED = "#AAB6CC"
RULE = "#47556B"
TEAL = "#56D6C9"
BLUE = "#69A9FF"
AMBER = "#FFB86B"
OXYGEN = "#FF7078"
CARBON = "#93A4BD"


def heading(label):
    title = Text(label, font="Segoe UI", weight=SEMIBOLD, font_size=38, color=FOREGROUND)
    title.to_edge(UP, buff=0.37)
    accent = Line(LEFT * 0.22, RIGHT * 0.22, color=TEAL, stroke_width=4)
    accent.next_to(title, DOWN, buff=0.16)
    return VGroup(title, accent)


def caption(label, font_size=23, color=MUTED):
    return Text(label, font="Segoe UI", font_size=font_size, color=color)


def co2_diagram(positions, spring_bonds=False):
    atoms = VGroup(*[
        Dot(position, radius=0.23, color=color)
        for position, color in zip(positions, (OXYGEN, CARBON, OXYGEN))
    ])
    bonds = VGroup()
    for start, end in zip(positions[:-1], positions[1:]):
        if spring_bonds:
            points = [start]
            for index in range(1, 16):
                offset = 0.13 if index % 2 else -0.13
                points.append(interpolate(start, end, index / 16) + UP * offset)
            points.append(end)
            bond = VMobject().set_points_as_corners(points).set_stroke(TEAL, width=3)
        else:
            bond = VGroup(*[
                Line(start + UP * offset, end + UP * offset, color=MUTED, stroke_width=3)
                for offset in (-0.065, 0.065)
            ])
        bonds.add(bond)
    return VGroup(bonds, atoms)


class PracticalExamplesOverview(Scene):
    """Introduce the four application areas from the Beamer deck."""

    def construct(self):
        self.camera.background_color = BACKGROUND
        title = heading("Practical examples of normal mode analysis")
        applications = [
            ("Molecular vibrations", "Identify molecules by their infrared absorption.", TEAL),
            ("Electrical circuits", "Find the resonances of coupled circuits.", BLUE),
            ("Musical instruments", "Relate fundamentals and harmonics to pitch and timbre.", AMBER),
            ("Structural vibrations", "Predict resonances in buildings and bridges.", FOREGROUND),
        ]
        rows = VGroup()
        for label, description, color in applications:
            name = caption(label, 26, color)
            summary = caption(description, 22)
            row = VGroup(name, summary).arrange(DOWN, aligned_edge=LEFT, buff=0.09)
            rows.add(row)
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(UP * 0.15)
        

        self.play(FadeIn(title[0]), Create(title[1]), run_time=0.85)
        self.play(LaggedStart(*(FadeIn(row, shift=UP * 0.10) for row in rows), lag_ratio=0.24),
                  run_time=2.0)
        self.wait(2.0)
        self.wait(1.8)


class MolecularVibrations(Scene):
    """Connect a molecular mass and spring model to its characteristic frequencies."""

    def construct(self):
        self.camera.background_color = BACKGROUND
        title = heading("Molecular vibrations")
        positions = [np.array([x, 1.75, 0]) for x in (-1.55, 0, 1.55)]
        molecule = co2_diagram(positions)
        atom_labels = VGroup(*[
            MathTex(symbol, font_size=27, color=color).next_to(point, UP, buff=0.35)
            for symbol, point, color in zip(
                ("O", "C", "O"), positions, (OXYGEN, CARBON, OXYGEN)
            )
        ])
        spring_model = co2_diagram(positions, spring_bonds=True)
        mass_labels = VGroup(*[
            MathTex(symbol, font_size=27, color=color).next_to(point, UP, buff=0.35)
            for symbol, point, color in zip(
                (r"m_{\mathrm O}", r"m_{\mathrm C}", r"m_{\mathrm O}"),
                positions, (OXYGEN, CARBON, OXYGEN),
            )
        ])
        model_note = caption("Near equilibrium, atoms act like masses and bonds like springs.")
        model_note.move_to(UP * 0.90)
        dynamics = MathTex(
            r"M\ddot{\mathbf q}+K\mathbf q=0", font_size=39, color=FOREGROUND,
        ).move_to(UP * 0.10)
        eigenproblem = MathTex(
            r"\mathbf q(t)=\mathbf u\cos(\omega t)"
            r"\quad\Longrightarrow\quad K\mathbf u=\omega^2M\mathbf u",
            font_size=34, color=BLUE,
        ).move_to(DOWN * 0.79)
        frequency = MathTex(
            r"\mathbf u:\ \text{pattern of motion}"
            r"\qquad f=\frac{\omega}{2\pi}:\ \text{characteristic frequency}",
            font_size=31, color=FOREGROUND,
        ).move_to(DOWN * 1.70)
        application = caption(
            "Infrared spectroscopy uses the absorption frequencies as a molecular fingerprint.",
            21, TEAL,
        ).to_edge(DOWN, buff=0.53)

        self.play(FadeIn(title[0]), Create(title[1]), run_time=0.8)
        self.play(FadeIn(molecule, atom_labels), run_time=0.8)
        self.wait(0.7)
        self.play(ReplacementTransform(molecule, spring_model),
                  ReplacementTransform(atom_labels, mass_labels), FadeIn(model_note),
                  run_time=1.1)
        self.play(Write(dynamics), run_time=0.9)
        self.play(Write(eigenproblem), run_time=1.2)
        self.play(Write(frequency), run_time=1.0)
        self.wait(1.2)
        self.play(FadeIn(application), run_time=0.6)
        self.wait(2.1)


class CO2NormalModes(Scene):
    """Animate two stretches and two perpendicular, degenerate bends."""

    def construct(self):
        self.camera.background_color = BACKGROUND
        title = heading("Normal modes of carbon dioxide")
        phase = ValueTracker(0)
        modes = [
            ("Symmetric stretch", 1333, [-0.50 * RIGHT, ORIGIN, 0.50 * RIGHT], TEAL),
            ("Asymmetric stretch", 2349, [0.36 * RIGHT, -0.96 * RIGHT, 0.36 * RIGHT], BLUE),
            ("Bend in the xy plane", 667, [0.31 * (RIGHT + UP), -0.83 * (RIGHT + UP),
                                          0.31 * (RIGHT + UP)], AMBER),
            ("Bend in the xz plane", 667, [0.43 * UP, -1.15 * UP, 0.43 * UP], AMBER),
        ]
        panels = VGroup()
        diagrams = VGroup()
        for (name, wavenumber, displacements, color), (x, y) in zip(
            modes, [(-3.22, 1.49), (3.22, 1.49), (-3.22, -1.06), (3.22, -1.06)]
        ):
            center = np.array([x, y, 0])
            panel = RoundedRectangle(
                width=5.94, height=2.29, corner_radius=0.14,
                stroke_color=RULE, stroke_width=1.5, fill_color="#111827", fill_opacity=0.65,
            ).move_to(center)
            label = caption(name, 24, color).move_to(center + UP * 0.76)
            number = MathTex(
                rf"\widetilde{{\nu}}\approx {wavenumber}\,\mathrm{{cm}}^{{-1}}",
                font_size=24, color=color,
            ).move_to(center + DOWN * 0.75)
            equilibrium = np.array([center + offset * RIGHT for offset in (-1.0, 0, 1.0)])
            displacement = np.array(displacements)

            def moving_molecule(rest=equilibrium, motion=displacement, rate=wavenumber / 667):
                return co2_diagram(rest + 0.34 * np.sin(rate * phase.get_value()) * motion)

            diagrams.add(always_redraw(moving_molecule))
            panels.add(VGroup(panel, label, number))

        takeaway = caption(
            "Four independent modes, three frequencies. The two bends share a frequency.",
            23, AMBER,
        ).to_edge(DOWN, buff=0.58)
        definition = caption(
            "This is degeneracy: independent eigenvectors with the same eigenvalue.",
            20,
        ).next_to(takeaway, UP, buff=0.16)

        self.play(FadeIn(title[0]), Create(title[1]), run_time=0.8)
        self.play(FadeIn(panels), FadeIn(diagrams), run_time=0.9)
        self.play(phase.animate.set_value(4 * PI), rate_func=linear, run_time=3.5)
        self.play(FadeIn(definition), FadeIn(takeaway), run_time=0.8)
        self.wait(2.15)


class InfraredAbsorption(Scene):
    """Show a photon matching the gap between adjacent vibrational levels."""

    def construct(self):
        self.camera.background_color = BACKGROUND
        title = heading("Characteristic frequencies and infrared absorption")
        x_left, x_right = -5.7, -1.12
        levels = (-1.17, 0.15, 1.47)
        energy_axis = Arrow(
            [x_left - 0.31, -1.65, 0], [x_left - 0.31, 1.9, 0],
            buff=0, stroke_width=2.3, color=MUTED,
        )
        energy_label = MathTex("E", font_size=28, color=MUTED)
        energy_label.next_to(energy_axis.get_end(), UP, buff=0.10)
        tier_lines = VGroup()
        tier_labels = VGroup()
        for index, y in enumerate(levels):
            tier_lines.add(Line([x_left, y, 0], [x_right, y, 0],
                                color=BLUE, stroke_width=2.8))
            tier_labels.add(MathTex(f"E_{index}", font_size=26, color=BLUE)
                            .next_to(tier_lines[-1], RIGHT, buff=0.12))
        transition = Arrow(
            [-2.47, levels[0], 0], [-2.47, levels[1], 0],
            buff=0, color=AMBER, stroke_width=4,
        )
        population = Dot([-2.47, levels[0], 0], radius=0.085, color=AMBER)
        wave_x = np.linspace(x_left + 0.18, -2.75, 85)
        photon = VMobject().set_points_smoothly([
            np.array([x, -0.51 + 0.12 * np.sin(12 * (x - wave_x[0])), 0])
            for x in wave_x
        ]).set_stroke(TEAL, width=3)
        photon_label = MathTex(r"hf_{\mathrm{IR}}", font_size=26, color=TEAL)
        photon_label.next_to(photon, UP, buff=0.09)

        energy_levels = MathTex(
            r"E_n=hf\left(n+\tfrac12\right),\qquad n=0,1,2,\ldots",
            font_size=31, color=FOREGROUND,
        )
        gap = MathTex(r"\Delta E=E_{n+1}-E_n=hf", font_size=33, color=BLUE)
        photon_energy = MathTex(r"E_{\mathrm{photon}}=hf_{\mathrm{IR}}",
                                font_size=33, color=TEAL)
        match = MathTex(
            r"hf_{\mathrm{IR}}=hf\quad\Longrightarrow\quad f_{\mathrm{IR}}=f",
            font_size=34, color=AMBER,
        )
        VGroup(energy_levels, gap, photon_energy, match).arrange(
            DOWN, aligned_edge=LEFT, buff=0.36,
        ).move_to([2.92, 0.26, 0])
        condition = caption(
            "Absorption also requires the vibration to change the molecule's electric dipole moment.",
            22,
        ).to_edge(DOWN, buff=0.56)

        self.play(FadeIn(title[0]), Create(title[1]), run_time=0.8)
        self.play(Create(energy_axis), FadeIn(energy_label), Create(tier_lines),
                  FadeIn(tier_labels), Write(energy_levels), run_time=1.3)
        self.play(Write(gap), FadeIn(population), run_time=0.8)
        self.play(Create(photon), FadeIn(photon_label), Write(photon_energy), run_time=1.0)
        self.play(Write(match), GrowArrow(transition), run_time=1.0)
        self.play(population.animate.move_to(transition.get_end()), FadeOut(photon, photon_label),
                  run_time=0.7)
        self.play(FadeIn(condition), run_time=0.65)
        self.wait(2.3)


class MethaneNormalModes(Scene):
    """Compare methane's four mode families and highlight its infrared bands."""

    def construct(self):
        self.camera.background_color = BACKGROUND
        title = heading("Normal modes of methane")
        summary = MathTex(
            r"\text{Tetrahedral }\mathrm{CH}_4:\quad"
            r"3(5)-6=9\ \text{vibrational modes, four frequencies}",
            font_size=30, color=MUTED,
        ).move_to(UP * 2.34)

        col_x = (-6.0, -1.30, 1.06, 3.52, 5.73)
        header_y = 1.41
        headers = VGroup(
            caption("Normal mode", 23, FOREGROUND),
            caption("Degeneracy", 23, FOREGROUND),
            VGroup(caption("Wavenumber", 23, FOREGROUND),
                   MathTex(r"\mathrm{cm}^{-1}", font_size=20, color=MUTED))
            .arrange(DOWN, buff=0.07),
            VGroup(caption("Wavelength", 23, FOREGROUND),
                   MathTex(r"\mu\mathrm m", font_size=20, color=MUTED))
            .arrange(DOWN, buff=0.07),
            caption("IR active", 23, FOREGROUND),
        )
        for column, x in zip(headers, col_x):
            column.move_to([x, header_y, 0])
        headers[0].shift(RIGHT * headers[0].width / 2)
        rule = Line([-6.12, 1.01, 0], [6.17, 1.01, 0], color=RULE, stroke_width=1.5)

        rows = VGroup()
        values = [
            ("Symmetric stretching", r"\nu_1", "1", "2917", "3.43", "No"),
            ("Symmetric bending", r"\nu_2", "2", "1534", "6.52", "No"),
            ("Asymmetric stretching", r"\nu_3", "3", "3019", "3.31", "Yes"),
            ("Asymmetric bending", r"\nu_4", "3", "1306", "7.66", "Yes"),
        ]
        for index, (mode, symbol, degeneracy, wavenumber, wavelength, active) in enumerate(values):
            y = 0.60 - 0.67 * index
            name = VGroup(caption(mode, 22, FOREGROUND),
                          MathTex(symbol, font_size=26, color=MUTED)).arrange(RIGHT, buff=0.16)
            name.move_to([col_x[0] + name.width / 2, y, 0])
            digits = VGroup(*[
                MathTex(value, font_size=29, color=TEAL if active == "Yes" and col == 3
                        else FOREGROUND).move_to([col_x[col], y, 0])
                for col, value in enumerate((degeneracy, wavenumber, wavelength), start=1)
            ])
            activity = caption(active, 23, TEAL if active == "Yes" else MUTED)
            activity.move_to([col_x[4], y, 0])
            rows.add(VGroup(name, digits, activity))

        highlight = RoundedRectangle(
            width=12.44, height=1.28, corner_radius=0.10,
            stroke_color=TEAL, stroke_width=1.5, fill_color=TEAL, fill_opacity=0.10,
        ).move_to([0.03, -1.075, 0]).set_z_index(-1)
        takeaway = MathTex(
            r"\text{IR-active fundamental bands near }"
            r"3.31\,\mu\mathrm m\ \text{ and }\ 7.66\,\mu\mathrm m",
            font_size=32, color=TEAL,
        ).to_edge(DOWN, buff=0.77)

        self.play(FadeIn(title[0]), Create(title[1]), FadeIn(summary), run_time=0.9)
        self.play(FadeIn(headers), Create(rule), run_time=0.7)
        self.play(LaggedStart(*(FadeIn(row, shift=UP * 0.09) for row in rows), lag_ratio=0.29),
                  run_time=1.6)
        self.wait(1.0)
        self.play(FadeIn(highlight), Write(takeaway), run_time=1.1)
        self.wait(2.4)


class MethaneGasDetection(Scene):
    """Follow the detector signal and compare the two bands' applications."""

    show_thank_you = True

    def construct(self):
        self.camera.background_color = BACKGROUND
        title = heading("Methane detection in gas leaks")
        image_path = Path(__file__).resolve().parent / "practical_examples_final" / "methane_detector.png"
        detector = ImageMobject(str(image_path)).scale_to_fit_height(3.7).move_to(UP * 0.36)
        measurement = caption(
            "A drop in transmitted intensity at 3.31 μm is used to estimate methane concentration.",
            22, FOREGROUND,
        ).move_to(DOWN * 2.42)
        alarm = caption("An alarm sounds when the estimate crosses the set threshold.", 22)
        alarm.next_to(measurement, DOWN, buff=0.21)

        selection = heading("Choosing a wavelength for methane detection")
        cards = VGroup()
        bands = [
            (r"3.31", TEAL, "Industrial gas detection",
             ("Portable detectors", "Pipeline and storage monitoring", "Workplace and mine safety")),
            (r"7.66", AMBER, "Thermal infrared monitoring",
             ("Satellite observations", "Atmospheric methane measurements", "Climate research")),
        ]
        for (band, color, label, uses), x in zip(bands, (-3.24, 3.24)):
            card = RoundedRectangle(
                width=5.92, height=3.64, corner_radius=0.16,
                stroke_color=color, stroke_width=1.5, fill_color="#111827", fill_opacity=0.7,
            ).move_to([x, 0.12, 0])
            wavelength = MathTex(rf"{band}\,\mu\mathrm m", font_size=47, color=color)
            use_heading = caption(label, 26, FOREGROUND)
            details = VGroup(*(caption(use, 23) for use in uses)).arrange(DOWN, buff=0.18)
            content = VGroup(wavelength, use_heading, details).arrange(DOWN, buff=0.30)
            content.move_to(card)
            cards.add(VGroup(card, content))
        reason = caption(
            "Strong absorption and available optical components make 3.31 μm useful for leak detectors.",
            21,
        ).to_edge(DOWN, buff=0.61)

        self.play(FadeIn(title[0]), Create(title[1]), run_time=0.8)
        self.play(FadeIn(detector, shift=UP * 0.12), run_time=0.9)
        self.play(FadeIn(measurement), FadeIn(alarm), run_time=0.8)
        self.wait(2.4)
        self.play(FadeOut(title, detector, measurement, alarm), run_time=0.5)
        self.play(FadeIn(selection[0]), Create(selection[1]), run_time=0.7)
        self.play(LaggedStart(*(FadeIn(card, shift=UP * 0.10) for card in cards), lag_ratio=0.3),
                  run_time=1.15)
        self.play(FadeIn(reason), run_time=0.55)
        self.wait(2.5)
        if self.show_thank_you:
            thanks = caption("Thank you!", 49, FOREGROUND)
            self.play(FadeOut(selection, cards, reason), FadeIn(thanks), run_time=0.7)
            self.wait(1.2)
