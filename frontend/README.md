## README

Please make sure you have already initialized your backend. 

# Getting Started

1. Make sure you have Next.js installed on your system. You can install Next.js here:
```bash
https://nodejs.org/en
```

2. Navigate into /frontend folder and create '.env.local'. Paste these contents inside. Keep port as 8000. (Replace the example IP address with your device's IPv4 address. IPv4 address can be obtained through 'ipconfig' in CMD)
```bash
NEXT_PUBLIC_API_URL=http://12.2.2.57:8000
```

3. Navigate into /frontend/src/lib/api.ts and change the URL at the top of the file to match your current IPv4. Keep the port as 8000.
```bash
const API_BASE_URL = "http://12.2.2.57:8000"
```

4. Install NPM dependencies
```bash
npm install
```

5. Run the development server in frontend folder:
```bash
npm run dev
```

6. To view the site on your device (local development):
```bash
http://localhost:3000
```

7. To view site from other devices on the same WiFi network, use your IPv4 address in URL:
```bash
http://12.2.2.57:3000
```

**Note:** For local development only (viewing on your own computer), you can use `NEXT_PUBLIC_API_URL=http://localhost:8000` in your `.env.local` file instead.