# u-pad1221-the-one-sentence-dev-horror-story-767a61c9: one-sentence dev horror story, written to entry.txt.
import os

STORY = "That celebratory glass of champagne froze in my hand the exact second Terraform proudly announced it had successfully destroyed our primary multi-region cluster."

output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(output_dir, exist_ok=True)

with open(os.path.join(output_dir, 'entry.txt'), 'w', encoding='utf-8') as f:
    f.write(STORY)
