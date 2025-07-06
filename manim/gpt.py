from manim import *

class TransformerArchitecture(Scene):
    def construct(self):
        self.camera.background_color = "#f5f5f5"  # light gray background

        def create_block(text, width, height, fill_color, font_size=20):
            rect = RoundedRectangle(width=width, height=height, corner_radius=0.1,
                                    stroke_color=BLACK, fill_color=fill_color, fill_opacity=1)
            label = Text(text, font_size=font_size, color=BLACK).move_to(rect.get_center())
            return VGroup(rect, label)

        def add_arrow(start, end, direction=DOWN, buff=0.05, curved=False):
            if curved:
                return CurvedArrow(start, end, angle=-PI/3, color=BLACK)
            return Arrow(start, end, buff=buff, color=BLACK)

        # Encoder stack
        encoder_blocks = [
            create_block("Multi-Head Attention", 3, 0.6, "#f9dda4"),
            create_block("Add & Norm", 3, 0.4, "#e0e0e0"),
            create_block("Feed Forward", 3, 0.6, "#add8e6"),
            create_block("Add & Norm", 3, 0.4, "#e0e0e0")
        ]
        encoder = VGroup(*encoder_blocks).arrange(DOWN, buff=0.1)

        encoder_box = SurroundingRectangle(encoder, color=BLACK, buff=0.2)
        encoder_label = Text("Nx", font_size=24).next_to(encoder_box, UP, buff=0.1)

        # Decoder stack
        decoder_blocks = [
            create_block("Masked Multi-Head Attention", 3.2, 0.6, "#f9dda4"),
            create_block("Add & Norm", 3.2, 0.4, "#e0e0e0"),
            create_block("Multi-Head Attention", 3.2, 0.6, "#f9dda4"),
            create_block("Add & Norm", 3.2, 0.4, "#e0e0e0"),
            create_block("Feed Forward", 3.2, 0.6, "#add8e6"),
            create_block("Add & Norm", 3.2, 0.4, "#e0e0e0")
        ]
        decoder = VGroup(*decoder_blocks).arrange(DOWN, buff=0.1)

        decoder_box = SurroundingRectangle(decoder, color=BLACK, buff=0.2)
        decoder_label = Text("Nx", font_size=24).next_to(decoder_box, UP, buff=0.1)

        # Input/Output Embeddings
        input_emb = create_block("Input Embedding", 3, 0.5, "#f4c2c2")
        input_pos = create_block("Positional Encoding", 3, 0.5, WHITE)
        plus_left = Text("+", font_size=24, color=BLACK)

        output_emb = create_block("Output Embedding", 3.2, 0.5, "#f4c2c2")
        output_pos = create_block("Positional Encoding", 3.2, 0.5, WHITE)
        plus_right = Text("+", font_size=24, color=BLACK)

        left_input_stack = VGroup(input_pos, plus_left, input_emb).arrange(DOWN, buff=0.1)
        right_output_stack = VGroup(output_pos, plus_right, output_emb).arrange(DOWN, buff=0.1)

        # Output Layer
        linear = create_block("Linear", 3.2, 0.5, "#add8e6")
        softmax = create_block("Softmax", 3.2, 0.5, "#c7e9c0")
        output_final = VGroup(softmax, linear).arrange(DOWN, buff=0.1)
        output_label = Text("Output Probabilities", font_size=20).next_to(softmax, UP)

        # Positioning
        left_input_stack.next_to(encoder, DOWN, buff=1)
        encoder_group = VGroup(encoder, encoder_box, encoder_label).move_to([-4, 0, 0])
        left_input_stack.next_to(encoder_group, DOWN)

        decoder_group = VGroup(decoder, decoder_box, decoder_label).move_to([4, 0, 0])
        right_output_stack.next_to(decoder_group, DOWN)
        output_final.next_to(decoder_group, UP, buff=0.8)
        output_label.next_to(output_final, UP)

        # Arrows
        arrows = VGroup(
            add_arrow(input_pos.get_top(), encoder_blocks[0].get_bottom()),
            add_arrow(output_pos.get_top(), decoder_blocks[-1].get_bottom()),
            add_arrow(decoder_blocks[0].get_top(), output_final[-1].get_bottom()),
            add_arrow(output_final[0].get_top(), output_label.get_bottom()),
            add_arrow(encoder_blocks[-1].get_left(), decoder_blocks[2].get_right(), curved=True)
        )

        # Inputs/Outputs Labels
        input_text = Text("Inputs", font_size=20).next_to(input_emb, DOWN)
        output_text = Text("Outputs (shifted right)", font_size=20).next_to(output_emb, DOWN)

        all_elements = VGroup(
            encoder_group, decoder_group,
            left_input_stack, right_output_stack,
            output_final, output_label,
            arrows, input_text, output_text
        )
        self.add(all_elements)