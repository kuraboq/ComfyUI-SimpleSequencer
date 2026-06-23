class SegmentSequencer:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "sequence_data": ("STRING", {
                    "multiline": True, 
                    "default": "0.5, 473\n20.6, 401\n37.2, 321\n50.5, 329\n64.2, 377\n80.0, 313\n93.0, 329\n106.6, 393\n123.0, 321\n136.2, 409"
                }),
                "cycle_index": ("INT", {"default": 0, "min": 0, "max": 1000}),
            }
        }
    
    RETURN_TYPES = ("FLOAT", "INT",)
    RETURN_NAMES = ("start_time", "frame_count",)
    FUNCTION = "get_values"
    CATEGORY = "CustomLogic"

    def get_values(self, sequence_data, cycle_index):
        # Split the text box into lines and ignore empty ones
        lines = [line.strip() for line in sequence_data.split('\n') if line.strip()]
        
        if not lines:
            return (0.0, 1)
            
        # Direct modulo math since you are now starting at index 0
        actual_index = cycle_index % len(lines)
        parts = lines[actual_index].split(',')
        
        try:
            start_time = float(parts[0].strip())
            frame_count = int(parts[1].strip())
        except Exception as e:
            print(f"Sequencer Error: Check your formatting on line {actual_index + 1}")
            start_time = 0.0
            frame_count = 1
            
        return (start_time, frame_count)

NODE_CLASS_MAPPINGS = {
    "SegmentSequencer": SegmentSequencer
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "SegmentSequencer": "Auto Segment Sequencer"
}