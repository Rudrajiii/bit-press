class FrequencyCounter:
    def __init__(self):
        self.frequencies = {}
    
    def analyze(self , text_string: str):
        """
        Processes a text string and updates the internal frequency map.
        """
        self.frequencies = {}
        for char in text_string:
            self.frequencies[char] = self.frequencies.get(char, 0) + 1
        return self.frequencies
    
    def get_frequency(self , char: str):
        """
        Returns the frequency count for a single character.
        """
        return self.frequencies.get(char , 0)
    
    def get_all_frequencies(self):
        """
        Returns the entire frequency map.
        """
        return self.frequencies