from manim import *

class GPTTransformerDiagram(Scene):
    def construct(self):
        self.camera.background_color = "#1e1e1e"

        title = Text("GPT-style Transformer Architecture", color=WHITE).scale(0.7).to_edge(UP)
        self.play(FadeIn(title))

        # Embedding
        embedding = Rectangle(width=2, height=1, color=BLUE).shift(LEFT * 5)
        emb_label = Text("Token Embedding", font_size=24).move_to(embedding.get_center())
        self.play(Create(embedding), Write(emb_label))

        # Positional Encoding
        pos_enc = Rectangle(width=2, height=1, color=GREEN).next_to(embedding, RIGHT, buff=0.5)
        pos_label = Text("Positional Encoding", font_size=20).scale(0.9).move_to(pos_enc.get_center())
        self.play(Create(pos_enc), Write(pos_label))

        # Add vector (Embedding + Position)
        plus = Text("+", font_size=40).next_to(pos_enc, RIGHT, buff=0.1)
        combined = Rectangle(width=2, height=1, color=YELLOW).next_to(plus, RIGHT, buff=0.1)
        combined_label = Text("Input to Transformer", font_size=20).scale(0.8).move_to(combined.get_center())
        self.play(Write(plus), Create(combined), Write(combined_label))

        # Transformer Blocks
        num_layers = 3
        transformer_blocks = VGroup()
        for i in range(num_layers):
            block = Rectangle(width=2.5, height=1.2, color=ORANGE)
            block_label = Text(f"Block {i+1}", font_size=20).scale(0.8).move_to(block.get_center())
            group = VGroup(block, block_label)
            if i == 0:
                group.next_to(combined, RIGHT, buff=0.7)
            else:
                group.next_to(transformer_blocks[-1], RIGHT, buff=0.4)
            transformer_blocks.add(group)
        self.play(*[Create(b[0]) for b in transformer_blocks], *[Write(b[1]) for b in transformer_blocks])

        # Output Linear + Softmax
        linear = Rectangle(width=2, height=1, color=PURPLE).next_to(transformer_blocks[-1], RIGHT, buff=0.7)
        linear_label = Text("Linear + Softmax", font_size=22).scale(0.9).move_to(linear.get_center())
        self.play(Create(linear), Write(linear_label))

        # Final output
        output = Rectangle(width=2, height=1, color=TEAL).next_to(linear, RIGHT, buff=0.5)
        output_label = Text("Predicted Token", font_size=20).scale(0.9).move_to(output.get_center())
        self.play(Create(output), Write(output_label))

        # Arrows between each part
        parts = [embedding, pos_enc, combined] + [b[0] for b in transformer_blocks] + [linear, output]
        arrows = [Arrow(p.get_right(), parts[i+1].get_left(), buff=0.1, color=WHITE) for i, p in enumerate(parts[:-1])]
        self.play(*[Create(arrow) for arrow in arrows])

        self.wait(2)
