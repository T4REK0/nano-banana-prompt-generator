#!/usr/bin/env python3
"""
Nano Banana Image Prompt Generator
Turns simple ideas into detailed, high-quality image prompts for Nano Banana 2 and Pro
Author: Your Name
GitHub: Your Repository
Version: 2.0.0
"""

import json
import random
import datetime
from pathlib import Path
from typing import Dict, List, Optional
import argparse
import os

class NanoBananaImagePromptGenerator:
    """
    Generates detailed, high-quality image prompts from simple ideas
    Optimized for Nano Banana 2 and Pro image generation models
    """
    
    def __init__(self, model_type: str = "pro"):
        self.model_type = model_type.lower()
        self.output_dir = Path("generated_image_prompts")
        self.output_dir.mkdir(exist_ok=True)
        
        # Image quality templates and components
        self.quality_boosters = self._init_quality_boosters()
        self.styles = self._init_styles()
        self.lighting = self._init_lighting()
        self.composition = self._init_composition()
        self.colors = self._init_colors()
        self.moods = self._init_moods()
        self.camera_settings = self._init_camera_settings()
        self.detail_enhancers = self._init_detail_enhancers()
        
    def _init_quality_boosters(self) -> List[str]:
        """High-quality image descriptors"""
        return [
            "8k resolution", "highly detailed", "photorealistic", "ultra HD",
            "masterpiece", "professional photography", "award winning", "cinematic",
            "sharp focus", "hyperrealistic", "unreal engine 5", "octane render",
            "ray tracing", "HDR", "DSLR quality", "medium format",
            "National Geographic quality", "Vogue photoshoot quality"
        ]
    
    def _init_styles(self) -> Dict[str, List[str]]:
        """Different artistic and photography styles"""
        return {
            "photography": [
                "landscape photography", "nature photography", "fine art photography",
                "editorial photography", "documentary style", "aerial photography"
            ],
            "artistic": [
                "digital art", "concept art", "matte painting", "oil painting",
                "watercolor", "charcoal sketch", "artstation trending"
            ],
            "cinematic": [
                "movie scene", "cinematic shot", "film still", "IMAX quality",
                "Hollywood production", "Wes Anderson style"
            ]
        }
    
    def _init_lighting(self) -> List[str]:
        """Lighting conditions and effects"""
        return [
            "golden hour", "blue hour", "dramatic lighting", "soft diffused light",
            "backlit", "rim lighting", "volumetric lighting", "god rays",
            "sunset glow", "moonlight", "studio lighting", "natural lighting",
            "twilight", "dawn light", "overcast soft light", "crepuscular rays"
        ]
    
    def _init_composition(self) -> List[str]:
        """Composition techniques"""
        return [
            "rule of thirds", "leading lines", "symmetrical composition",
            "framing composition", "deep depth of field", "shallow depth of field",
            "wide angle", "telephoto lens", "macro shot", "aerial view",
            "low angle shot", "high angle shot", "Dutch angle"
        ]
    
    def _init_colors(self) -> List[str]:
        """Color schemes and palettes"""
        return {
            "warm": ["warm tones", "golden hues", "sunset colors", "amber and orange"],
            "cool": ["cool tones", "blue hour colors", "icy blues", "moody blues"],
            "vibrant": ["vibrant colors", "high saturation", "rich colors", "colorful"],
            "muted": ["muted tones", "desaturated", "vintage colors", "faded film look"],
            "monochrome": ["black and white", "sepia tone", "monochromatic"]
        }
    
    def _init_moods(self) -> List[str]:
        """Atmospheric moods and emotions"""
        return [
            "serene", "peaceful", "dramatic", "mysterious", "romantic",
            "melancholic", "hopeful", "epic", "tranquil", "dreamy",
            "ethereal", "majestic", "intimate", "grandiose"
        ]
    
    def _init_camera_settings(self) -> List[str]:
        """Camera and lens specifications"""
        return [
            "f/2.8 aperture", "85mm lens", "24-70mm lens", "macro lens",
            "long exposure", "fast shutter speed", "bokeh effect",
            "tilt-shift effect", "fisheye lens", "panoramic view"
        ]
    
    def _init_detail_enhancers(self) -> List[str]:
        """Additional detail descriptors"""
        return [
            "intricate details", "sharp textures", "crisp clarity",
            "perfect exposure", "no noise", "clean lines",
            "detailed foreground", "detailed background", "depth of field"
        ]
    
    def generate_image_prompt(self, simple_idea: str, custom_params: Optional[Dict] = None) -> Dict:
        """
        Convert a simple idea into a detailed image prompt
        
        Args:
            simple_idea: Basic description (e.g., "picture of sky look real")
            custom_params: Optional custom parameters
            
        Returns:
            Dictionary with generated prompt and metadata
        """
        params = custom_params or {}
        
        # Parse the simple idea to understand the subject
        subject = self._parse_subject(simple_idea)
        
        # Build the detailed prompt components
        components = []
        
        # 1. Main subject (expanded)
        components.append(self._expand_subject(subject, params))
        
        # 2. Quality boosters
        quality = self._select_quality_boosters(params.get('quality_level', 'high'))
        components.append(f", {quality}")
        
        # 3. Style
        style = self._select_style(params.get('style', 'photography'))
        components.append(f", {style}")
        
        # 4. Lighting
        lighting = self._select_lighting(params.get('lighting', 'golden hour'))
        components.append(f", {lighting}")
        
        # 5. Composition
        comp = self._select_composition(params.get('composition', 'dynamic'))
        components.append(f", {comp}")
        
        # 6. Colors
        colors = self._select_colors(params.get('color_scheme', 'vibrant'))
        components.append(f", {colors}")
        
        # 7. Mood
        mood = self._select_mood(params.get('mood', 'serene'))
        components.append(f", {mood} atmosphere")
        
        # 8. Camera settings
        camera = self._select_camera_settings(params.get('camera_type', 'professional'))
        components.append(f", {camera}")
        
        # 9. Additional details
        details = self._select_details(params.get('detail_level', 'high'))
        components.append(f", {details}")
        
        # 10. Model-specific optimization
        model_opt = self._get_model_optimization()
        components.append(f", {model_opt}")
        
        # Combine all components
        full_prompt = "".join(components)
        
        # Create output structure
        output = {
            "metadata": {
                "generated_at": datetime.datetime.now().isoformat(),
                "model_type": self.model_type,
                "simple_idea": simple_idea
            },
            "prompt": full_prompt,
            "simple_idea": simple_idea,
            "components": {
                "subject": subject,
                "quality": quality,
                "style": style,
                "lighting": lighting,
                "composition": comp,
                "colors": colors,
                "mood": mood,
                "camera": camera,
                "details": details
            },
            "negative_prompt": self._generate_negative_prompt(params),
            "parameters": self._get_generation_parameters()
        }
        
        return output
    
    def _parse_subject(self, simple_idea: str) -> Dict:
        """Parse the simple idea to extract subject and key elements"""
        # This is a simple parser - can be enhanced with NLP
        words = simple_idea.lower().split()
        
        subject = {
            'main': simple_idea,
            'type': self._determine_subject_type(simple_idea),
            'key_elements': words
        }
        
        return subject
    
    def _determine_subject_type(self, idea: str) -> str:
        """Determine the type of subject"""
        nature_keywords = ['sky', 'landscape', 'mountain', 'ocean', 'forest', 'tree', 'flower']
        portrait_keywords = ['person', 'face', 'portrait', 'woman', 'man', 'child']
        urban_keywords = ['city', 'building', 'street', 'architecture', 'urban']
        
        idea_lower = idea.lower()
        
        if any(word in idea_lower for word in nature_keywords):
            return "nature"
        elif any(word in idea_lower for word in portrait_keywords):
            return "portrait"
        elif any(word in idea_lower for word in urban_keywords):
            return "urban"
        else:
            return "general"
    
    def _expand_subject(self, subject: Dict, params: Dict) -> str:
        """Expand the simple subject with descriptive details"""
        main_idea = subject['main']
        
        # Subject-specific expansions
        if subject['type'] == 'nature':
            expansions = {
                'sky': 'dramatic sky with wispy clouds and deep blues',
                'sunset': 'spectacular sunset with vibrant orange and pink hues',
                'mountain': 'majestic mountain peak with snow-capped summit',
                'ocean': 'crystal clear ocean waters with gentle waves',
                'forest': 'misty forest with ancient trees and dappled sunlight',
                'default': 'beautiful natural scene'
            }
        elif subject['type'] == 'portrait':
            expansions = {
                'person': 'elegant person with expressive features',
                'face': 'detailed face with perfect skin texture',
                'default': 'stunning portrait'
            }
        else:
            expansions = {'default': 'beautiful scene'}
        
        # Find matching expansion
        expanded = main_idea
        for key, value in expansions.items():
            if key in main_idea.lower():
                expanded = value
                break
        
        return expanded
    
    def _select_quality_boosters(self, level: str) -> str:
        """Select quality boosters based on desired level"""
        if level == 'ultra':
            return ", ".join(random.sample(self.quality_boosters, 6))
        elif level == 'high':
            return ", ".join(random.sample(self.quality_boosters, 4))
        else:
            return ", ".join(random.sample(self.quality_boosters, 2))
    
    def _select_style(self, style_type: str) -> str:
        """Select artistic style"""
        if style_type in self.styles:
            return random.choice(self.styles[style_type])
        return random.choice(self.styles['photography'])
    
    def _select_lighting(self, preference: str) -> str:
        """Select lighting condition"""
        return random.choice(self.lighting)
    
    def _select_composition(self, comp_type: str) -> str:
        """Select composition technique"""
        return random.choice(self.composition)
    
    def _select_colors(self, scheme: str) -> str:
        """Select color scheme"""
        if scheme in self.colors:
            return random.choice(self.colors[scheme])
        return random.choice(self.colors['vibrant'])
    
    def _select_mood(self, mood_pref: str) -> str:
        """Select mood"""
        return random.choice(self.moods)
    
    def _select_camera_settings(self, camera_type: str) -> str:
        """Select camera settings"""
        return random.choice(self.camera_settings)
    
    def _select_details(self, detail_level: str) -> str:
        """Select detail enhancers"""
        if detail_level == 'high':
            return ", ".join(random.sample(self.detail_enhancers, 4))
        return ", ".join(random.sample(self.detail_enhancers, 2))
    
    def _get_model_optimization(self) -> str:
        """Get model-specific optimization"""
        if self.model_type == "pro":
            return "optimized for Nano Banana Pro, maximum detail, perfect anatomy"
        else:
            return "optimized for Nano Banana 2, clean output, efficient generation"
    
    def _generate_negative_prompt(self, params: Dict) -> str:
        """Generate negative prompt to avoid common issues"""
        negative_elements = [
            "blurry", "low quality", "distorted", "ugly", "bad anatomy",
            "extra limbs", "watermark", "signature", "text", "logo",
            "disfigured", "deformed", "bad proportions", "duplicate",
            "mutation", "out of frame", "extra fingers", "mutated hands",
            "poorly drawn hands", "poorly drawn face", "bad art"
        ]
        
        return ", ".join(random.sample(negative_elements, 8))
    
    def _get_generation_parameters(self) -> Dict:
        """Get recommended generation parameters"""
        if self.model_type == "pro":
            return {
                "steps": 50,
                "cfg_scale": 7.5,
                "sampler": "DPM++ 2M Karras",
                "width": 1024,
                "height": 1024
            }
        else:
            return {
                "steps": 30,
                "cfg_scale": 7.0,
                "sampler": "Euler a",
                "width": 768,
                "height": 768
            }
    
    def save_prompt(self, prompt_data: Dict, filename: Optional[str] = None) -> Path:
        """Save generated prompt to file"""
        if filename is None:
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            # Create safe filename from simple idea
            idea_slug = prompt_data['simple_idea'].replace(' ', '_')[:30]
            filename = f"image_prompt_{idea_slug}_{timestamp}.json"
        
        filepath = self.output_dir / filename
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(prompt_data, f, indent=2, ensure_ascii=False)
        
        # Also save just the prompt text
        clean_filename = filepath.stem + "_prompt.txt"
        clean_filepath = self.output_dir / clean_filename
        
        with open(clean_filepath, 'w', encoding='utf-8') as f:
            f.write(prompt_data['prompt'])
            f.write("\n\n--- NEGATIVE PROMPT ---\n")
            f.write(prompt_data['negative_prompt'])
        
        return filepath
    
    def interactive_mode(self):
        """Run interactive prompt generation mode"""
        print("\n" + "="*60)
        print("🎨 NANO BANANA IMAGE PROMPT GENERATOR")
        print("="*60)
        print("Turn simple ideas into detailed image prompts!")
        
        while True:
            print("\n" + "-"*60)
            idea = input("\n📝 Describe what you want to see (or 'quit' to exit):\n> ").strip()
            
            if idea.lower() in ['quit', 'exit', 'q']:
                break
            
            if not idea:
                continue
            
            print("\n⚙️  Customization options (press Enter to use defaults):")
            
            # Get preferences
            style = input("Style [photography/artistic/cinematic]: ").strip().lower()
            if style not in ['photography', 'artistic', 'cinematic']:
                style = 'photography'
            
            mood = input("Mood [serene/dramatic/mysterious/romantic]: ").strip().lower()
            if mood not in ['serene', 'dramatic', 'mysterious', 'romantic']:
                mood = 'serene'
            
            lighting = input("Lighting [golden hour/blue hour/dramatic/natural]: ").strip().lower()
            
            print("\n🔄 Generating your prompt...")
            
            # Generate the prompt
            params = {
                'style': style,
                'mood': mood,
                'lighting': lighting if lighting else None,
                'quality_level': 'ultra',
                'detail_level': 'high'
            }
            
            prompt_data = self.generate_image_prompt(idea, params)
            
            print("\n" + "="*60)
            print("📋 GENERATED PROMPT")
            print("="*60)
            print("\n" + prompt_data['prompt'])
            print("\n" + "-"*60)
            print("❌ NEGATIVE PROMPT:")
            print(prompt_data['negative_prompt'])
            print("\n" + "-"*60)
            print("⚙️  RECOMMENDED SETTINGS:")
            for key, value in prompt_data['parameters'].items():
                print(f"  {key}: {value}")
            
            # Save option
            save = input("\n💾 Save this prompt? (y/n): ").strip().lower()
            if save == 'y':
                filepath = self.save_prompt(prompt_data)
                print(f"✅ Saved to: {filepath}")
            
            print("\n" + "="*60)


def main():
    parser = argparse.ArgumentParser(description="Nano Banana Image Prompt Generator")
    parser.add_argument("--model", choices=["nano2", "pro"], default="pro",
                       help="Model type to optimize for")
    parser.add_argument("--idea", type=str, 
                       help="Simple idea (e.g., 'picture of sky look real')")
    parser.add_argument("--style", choices=["photography", "artistic", "cinematic"],
                       default="photography", help="Artistic style")
    parser.add_argument("--mood", type=str, default="serene", help="Atmospheric mood")
    parser.add_argument("--output", type=str, help="Output filename")
    parser.add_argument("--interactive", action="store_true", 
                       help="Run in interactive mode")
    
    args = parser.parse_args()
    
    generator = NanoBananaImagePromptGenerator(model_type=args.model)
    
    if args.interactive:
        generator.interactive_mode()
        return
    
    if args.idea:
        print(f"\n🎨 Generating prompt for: '{args.idea}'")
        
        params = {
            'style': args.style,
            'mood': args.mood
        }
        
        prompt_data = generator.generate_image_prompt(args.idea, params)
        
        print("\n" + "="*60)
        print("📋 GENERATED PROMPT")
        print("="*60)
        print("\n" + prompt_data['prompt'])
        print("\n" + "-"*60)
        print("❌ NEGATIVE PROMPT:")
        print(prompt_data['negative_prompt'])
        
        if args.output:
            filepath = generator.save_prompt(prompt_data, args.output)
            print(f"\n✅ Saved to: {filepath}")
    else:
        parser.print_help()
        print("\nExample usage:")
        print("  python script.py --idea \"picture of sky look real\"")
        print("  python script.py --idea \"beautiful sunset at beach\" --style photography --mood romantic")
        print("  python script.py --interactive")


if __name__ == "__main__":
    main()
