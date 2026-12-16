# Phishing URL Detection

This project is a simple Express application designed to detect phishing URLs. It provides an API endpoint that allows users to check whether a given URL is safe or potentially harmful.

## Table of Contents

- [Installation](#installation)
- [Usage](#usage)
- [API Endpoint](#api-endpoint)
- [Contributing](#contributing)
- [License](#license)

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/yourusername/phishing-url-detection.git
   ```

2. Navigate to the project directory:
   ```
   cd phishing-url-detection
   ```

3. Install the dependencies:
   ```
   npm install
   ```

## Usage

To start the application, run the following command:
```
npm start
```

The application will be running on `http://localhost:3000`.

## API Endpoint

### Check URL

- **Endpoint:** `/check-url`
- **Method:** `POST`
- **Request Body:**
  ```json
  {
    "url": "http://example.com"
  }
  ```
- **Response:**
  - **200 OK**: Returns a JSON object indicating whether the URL is safe or potentially harmful.
  - **400 Bad Request**: If the URL is not provided or is invalid.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue.

## License

This project is licensed under the MIT License.