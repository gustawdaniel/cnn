from manim import *

class TransformerFigureOne(Scene):
    def construct(self):
        self.camera.background_color = WHITE

        def labeled_box(label, width, height, color, font_size=20):
            box = Rectangle(width=width, height=height, color=BLACK, fill_color=color, fill_opacity=1)
            text = Text(label, font_size=font_size, color=BLACK).move_to(box.get_center())
            return VGroup(box, text)

        # === Encoder Components ===
        encoder_x = -4
        y_start = -1.5
        spacing = 1.1

        enc_mha = labeled_box("Multi-Head\nAttention", 2.5, 0.8, color="#f9dda4")  # peach
        enc_norm1 = labeled_box("Add & Norm", 2.5, 0.5, color="#f7f7f7")
        enc_ffn = labeled_box("Feed Forward", 2.5, 0.8, color="#add8e6")  # light blue
        enc_norm2 = labeled_box("Add & Norm", 2.5, 0.5, color="#f7f7f7")

        encoder_stack = VGroup(
            enc_norm2, enc_ffn, enc_norm1, enc_mha
        ).arrange(DOWN, buff=0.15).move_to([encoder_x, y_start, 0])

        encoder_box = SurroundingRectangle(encoder_stack, buff=0.25, color=BLACK)
        encoder_label = Text("Nx", font_size=20).next_to(encoder_box, UP, buff=0.1)

        # === Decoder Components ===
        decoder_x = 4

        dec_masked_mha = labeled_box("Masked\nMulti-Head\nAttention", 2.8, 1.0, "#f9dda4")
        dec_norm1 = labeled_box("Add & Norm", 2.8, 0.5, "#f7f7f7")
        dec_mha = labeled_box("Multi-Head\nAttention", 2.8, 0.8, "#f9dda4")
        dec_norm2 = labeled_box("Add & Norm", 2.8, 0.5, "#f7f7f7")
        dec_ffn = labeled_box("Feed Forward", 2.8, 0.8, "#add8e6")
        dec_norm3 = labeled_box("Add & Norm", 2.8, 0.5, "#f7f7f7")

        decoder_stack = VGroup(
            dec_norm3, dec_ffn, dec_norm2, dec_mha, dec_norm1, dec_masked_mha
        ).arrange(DOWN, buff=0.15).move_to([decoder_x, y_start, 0])

        decoder_box = SurroundingRectangle(decoder_stack, buff=0.25, color=BLACK)
        decoder_label = Text("Nx", font_size=20).next_to(decoder_box, UP, buff=0.1)

        # === Embedding + Positional Encoding ===
        input_emb = labeled_box("Input\nEmbedding", 2.5, 0.6, "#f4c2c2").move_to([encoder_x, -3.5, 0])
        input_pos = labeled_box("Positional\nEncoding", 2.5, 0.6, WHITE).next_to(input_emb, DOWN, buff=0.15)

        output_emb = labeled_box("Output\nEmbedding", 2.8, 0.6, "#f4c2c2").move_to([decoder_x, -3.5, 0])
        output_pos = labeled_box("Positional\nEncoding", 2.8, 0.6, WHITE).next_to(output_emb, DOWN, buff=0.15)

        # Circle additions
        plus_left = Text("+", font_size=28).next_to(input_emb, DOWN, buff=0.05)
        plus_right = Text("+", font_size=28).next_to(output_emb, DOWN, buff=0.05)

        # === Output Projection ===
        linear = labeled_box("Linear", 2.8, 0.6, "#add8e6").move_to([decoder_x, 3.5, 0])
        softmax = labeled_box("Softmax", 2.8, 0.6, "#c7e9c0").next_to(linear, UP, buff=0.15)
        output_label = Text("Output\nProbabilities", font_size=20).next_to(softmax, UP)

        # === Arrows ===
        arrows = [
            Arrow(input_pos.get_top(), encoder_stack[-1].get_bottom(), buff=0.1, stroke_width=1.5, color=BLACK),
            Arrow(output_pos.get_top(), decoder_stack[-1].get_bottom(), buff=0.1, stroke_width=1.5, color=BLACK),
            Arrow(decoder_stack[0].get_top(), linear.get_bottom(), buff=0.1, stroke_width=1.5, color=BLACK),
            Arrow(linear.get_top(), softmax.get_bottom(), buff=0.1, stroke_width=1.5, color=BLACK),
        ]

        # Encoder to Decoder cross-attention
        cross = Arrow(
            encoder_stack[0].get_right(),
            decoder_stack[3].get_left(),
            buff=0.1,
            stroke_width=1.5,
            color=BLACK
        )

        # Inputs/outputs labels
        inputs_label = Text("Inputs", font_size=20).next_to(input_pos, DOWN)
        outputs_label = Text("Outputs\n(shifted right)", font_size=20).next_to(output_pos, DOWN)

        # Add all
        self.add(
            encoder_stack, decoder_stack,
            encoder_box, decoder_box,
            encoder_label, decoder_label,
            input_emb, input_pos, plus_left,
            output_emb, output_pos, plus_right,
            linear, softmax, output_label,
            inputs_label, outputs_label,
            *arrows, cross
        )
        self.wait()
