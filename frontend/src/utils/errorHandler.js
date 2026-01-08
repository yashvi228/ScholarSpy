/**
 * Utility function to safely convert any error to a string
 * This prevents React from trying to render error objects
 * ALWAYS returns a string, never an object
 */
export const safeErrorToString = (error) => {
  // Handle null/undefined
  if (!error) {
    return 'An unknown error occurred';
  }

  // If it's already a string, return it immediately
  if (typeof error === 'string') {
    return error;
  }

  // If it's a number, convert to string
  if (typeof error === 'number' || typeof error === 'boolean') {
    return String(error);
  }

  // If it's an axios error response
  if (error && typeof error === 'object' && error.response?.data) {
    const errorData = error.response.data;
    
    // Handle validation errors (422) - FastAPI format with array of { field, message, type }
    if (Array.isArray(errorData.detail)) {
      const errorMessages = [];
      
      for (const err of errorData.detail) {
        if (!err || typeof err !== 'object') continue;
        
        let message = null;
        
        // Handle FastAPI validation error format: { field, message, type }
        if (err.message && typeof err.message === 'string') {
          const field = err.field && typeof err.field === 'string' && err.field !== 'request' 
            ? `${err.field}: ` 
            : '';
          message = `${field}${err.message}`;
        } 
        // Handle Pydantic validation error format: { loc, msg, type }
        else if (err.msg && typeof err.msg === 'string') {
          let field = '';
          if (err.loc) {
            if (Array.isArray(err.loc)) {
              field = err.loc
                .filter(l => l !== 'body' && l !== 'request')
                .map(l => String(l))
                .join('.');
            } else {
              field = String(err.loc);
            }
          }
          message = field ? `${field}: ${err.msg}` : err.msg;
        }
        
        if (message && typeof message === 'string') {
          errorMessages.push(message);
        }
      }
      
      if (errorMessages.length > 0) {
        return errorMessages.join(', ');
      }
      
      // If no valid messages found, return generic message
      return 'Validation error. Please check your input.';
    }
    
    // Handle string detail
    if (typeof errorData.detail === 'string') {
      return errorData.detail;
    }
    
    // Handle message field
    if (errorData.message && typeof errorData.message === 'string') {
      return errorData.message;
    }
  }

  // If it's an error object with a message property
  if (error && typeof error === 'object' && error.message && typeof error.message === 'string') {
    return error.message;
  }

  // Handle network errors
  if (error && typeof error === 'object' && (error.code === 'ERR_NETWORK' || error.message === 'Network Error')) {
    return 'Network error. Please check if the backend server is running.';
  }

  // Last resort: return generic message (NEVER return an object or try to stringify complex objects)
  return 'An error occurred. Please try again.';
};


