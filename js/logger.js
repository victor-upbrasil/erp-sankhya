/**
 * Logger Module - Debug and error logging
 * Configurable logging with different output levels
 */

/**
 * Application Logger
 */
class Logger {
  static LOG_LEVELS = {
    DEBUG: 0,
    INFO: 1,
    WARN: 2,
    ERROR: 3,
    SILENT: 4
  };

  constructor(minLevel = Logger.LOG_LEVELS.DEBUG, debugElement = null) {
    this.minLevel = minLevel;
    this.debugElement = debugElement;
    this.logs = [];
  }

  /**
   * Format log entry with timestamp
   * @param {string} message - Log message
   * @param {string} level - Log level
   * @returns {string} Formatted message
   */
  static formatMessage(message, level = 'INFO') {
    const time = new Date().toLocaleTimeString('pt-BR');
    return `[${time}] [${level}] ${message}`;
  }

  /**
   * Log debug message
   * @param {string} message - Message to log
   */
  debug(message) {
    this.log(message, 'DEBUG', Logger.LOG_LEVELS.DEBUG);
  }

  /**
   * Log info message
   * @param {string} message - Message to log
   */
  info(message) {
    this.log(message, 'INFO', Logger.LOG_LEVELS.INFO);
  }

  /**
   * Log warning message
   * @param {string} message - Message to log
   */
  warn(message) {
    this.log(message, 'WARN', Logger.LOG_LEVELS.WARN);
  }

  /**
   * Log error message
   * @param {string} message - Message to log
   */
  error(message) {
    this.log(message, 'ERROR', Logger.LOG_LEVELS.ERROR);
  }

  /**
   * Internal log method
   * @param {string} message - Message to log
   * @param {string} level - Level name
   * @param {number} levelValue - Level value
   */
  log(message, level, levelValue) {
    if (levelValue < this.minLevel) return;

    const formatted = Logger.formatMessage(message, level);
    this.logs.push(formatted);

    // Output to console
    console[level.toLowerCase()](message);

    // Output to debug element if available
    if (this.debugElement) {
      this.debugElement.textContent += formatted + '\n';
      this.debugElement.scrollTop = this.debugElement.scrollHeight;
    }
  }

  /**
   * Clear logs
   */
  clear() {
    this.logs = [];
    if (this.debugElement) {
      this.debugElement.textContent = '';
    }
  }

  /**
   * Get all logs
   * @returns {Array<string>}
   */
  getLogs() {
    return [...this.logs];
  }

  /**
   * Set debug element
   * @param {HTMLElement} element - Debug output element
   */
  setDebugElement(element) {
    this.debugElement = element;
  }
}

// Global logger instance
const globalLogger = new Logger(Logger.LOG_LEVELS.DEBUG);

// Export
if (typeof module !== 'undefined' && module.exports) {
  module.exports = { Logger, globalLogger };
}