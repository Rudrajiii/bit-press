class FrequencyCounter:
    def __init__(self):
        self.frequencies = {}
    
    def analyze(self , text_string: str):
        """
        Processes a text string and updates the internal frequency map.
        """
        self.frequencies = {}
        for char in text_string:
            if char in self.frequencies:
                self.frequencies[char] += 1
            else:
                self.frequencies[char] = 1
        return self.frequencies
    
    def get_frequency(self , char: str):
        """
        Returns the frequency count for a single character.
        """
        if char in self.frequencies:
            return self.frequencies[char]
        
        return 0
    
    def get_all_frequencies(self):
        """
        Returns the entire frequency map.
        """
        return self.frequencies