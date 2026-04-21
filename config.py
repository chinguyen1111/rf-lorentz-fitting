import logging 

# Configuration for data processing and plotting
FREQ = "周波数[Hz]"
REAL = "Re[⊿s21(Hex)]"
IMAG = "Im[⊿s21(Hex)]"

# Configuration for CSV file handling
CSV_USECOLS = [0, 3, 6]  
CSV_DTYPE = "float32"       
CSV_ENCODING_PRIMARY = "utf-8"
CSV_ENCODING_FALLBACK = "cp932"

# Configuration for plotting size
HTML_WIDTH = 1920
HTML_HEIGHT = 1080
PLOT_DPI = 150
PLOT_SIZE = (10, 8)

# Configuration for colors in plots
COLOR_ORIGINAL = 'rgb(31, 119, 180)'   # Blue
COLOR_SLICED = 'rgb(255, 127, 14)'     # Orange
COLOR_FITTING = 'rgb(44, 160, 44)'     # Green
COLOR_POINT = 'rgb(214, 39, 40)'       # Red

# Logging settings
LOG_FORMAT = '%(asctime)s - %(levelname)s - %(message)s'
LOG_DATE_FORMAT = '%Y-%m-%d %H:%M:%S'
LOG_LEVEL = logging.INFO    
