from manim import *

class TransformerArchitecture(Scene):
    def construct(self):
        self.camera.background_color = "#ffffff"

        def block(name, width, height, color, text_color=BLACK):
            rect = Rectangle(width=width, height=height, color=color, fill_opacity=1)
            label = Text(name, font_size=20, color=text_color).move_to(rect.get_center())
            return VGroup(rect, label)

        encoder_blocks = []
        decoder_blocks = []

        # Encoder stack: bottom to top
        encoder_y = -2
        encoder_x = -4
        enc_colors = [BLUE, GREEN, BLUE, GREEN]  # Alternating colors for clarity
        enc_labels = ["Input Embedding + Pos Encoding", "Multi-Head Attention", "Add & Norm", "Feed Forward"]

        for i, label in enumerate(enc_labels):
            b = block(label, 3.2, 0.7, enc_colors[i % 2])
            b.move_to([encoder_x, encoder_y + i * 1.0, 0])
            encoder_blocks.append(b)
            self.add(b)

        # Decoder stack: bottom to top
        decoder_y = -2
        decoder_x = 4
        dec_colors = [BLUE, BLUE, GREEN, BLUE, GREEN, PURPLE]
        dec_labels = [
            "Output Embedding + Pos Encoding",
            "Masked Multi-Head Attention",
            "Add & Norm",
            "Multi-Head Attention (enc-dec)",
            "Add & Norm",
            "Feed Forward"
        ]

        for i, label in enumerate(dec_labels):
            b = block(label, 3.6, 0.7, dec_colors[i % len(dec_colors)])
            b.move_to([decoder_x, decoder_y + i * 1.0, 0])
            decoder_blocks.append(b)
            self.add(b)

        # Output layer (top of decoder)
        out = block("Linear + Softmax", 3.2, 0.7, ORANGE)
        out.move_to([decoder_x, decoder_y + len(dec_labels) * 1.0, 0])
        self.add(out)

        # Arrows from encoder top to decoder attention
        enc_to_dec = Arrow(
            encoder_blocks[-1].get_right(),
            decoder_blocks[3].get_left(),
            buff=0.1,
            stroke_width=2,
            color=BLACK
        )
        self.add(enc_to_dec)

        # Arrows from input to encoder and decoder bottoms
        input_arrow = Arrow(
            LEFT * 6,
            encoder_blocks[0].get_left(),
            buff=0.1,
            stroke_width=2,
            color=BLACK
        )
        output_arrow = Arrow(
            RIGHT * 6,
            decoder_blocks[0].get_right(),
            buff=0.1,
            stroke_width=2,
            color=BLACK
        )
        self.add(input_arrow, output_arrow)

        # Labels for encoder/decoder
        encoder_label = Text("Encoder Stack", font_size=24, color=BLACK).next_to(encoder_blocks[-1], UP, buff=0.5)
        decoder_label = Text("Decoder Stack", font_size=24, color=BLACK).next_to(out, UP, buff=0.5)
        self.add(encoder_label, decoder_label)

        # Wait to render as a still frame
        self.wait()
