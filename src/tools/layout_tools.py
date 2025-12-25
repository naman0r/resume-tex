class LayoutTools:
    
    @staticmethod
    def check_line_count(text: str, max_lines: int = 6) -> str:
        """
        Checks if the text fits within the specified number of lines.
        Assuming approximately 100 characters per line as a heuristic.
        """
        try:
            lines = text.strip().split('\n')
            actual_lines = 0
            for line in lines:
                # simple heuristic: 1 line + 1 for every 100 chars
                if len(line.strip()) == 0: continue
                actual_lines += 1 + (len(line) // 100)
            
            if actual_lines <= max_lines:
                return f"PASS: Text fits in {actual_lines} lines (limit: {max_lines})."
            else:
                return f"FAIL: Text takes ~{actual_lines} lines (limit: {max_lines}). Please shorten."
        except:
            return "FAIL: Error checking line count."

    @staticmethod
    def check_char_counts(text: str, max_chars_per_bullet: int = 200) -> str:
        """
        Checks if each bullet point is within the character limit.
        """
        try:
            bullets = [b.strip() for b in text.split('\n') if b.strip().startswith('-')]
            failures = []
            for i, b in enumerate(bullets):
                length = len(b)
                if length > max_chars_per_bullet:
                    failures.append(f"Bullet {i+1} is {length} chars (limit: {max_chars_per_bullet})")
            
            if not failures:
                return "PASS: All bullet points are within character limits."
            else:
                return "FAIL: " + "; ".join(failures)
        except:
            return "FAIL: Error checking char counts."
