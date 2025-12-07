## README

Please make sure you have already initialized your backend. 

# Getting Started

1. Navigate into /frontend folder and create '.env.local'. Paste these contents inside. (Replace the example IP address with your device's IPv4 address. IPv4 address can be obtained through 'ipconfig' in CMD)
```
NEXT_PUBLIC_API_URL=http://12.2.2.57:8000
```

2. Install NPM dependencies
```bash
npm install
```

3. Run the development server in frontend folder:
```bash
npm run dev
```

4. To view the site on your device (local development):
```bash
http://localhost:3000
```

5. To view site from other devices on the same WiFi network, use your IPv4 address in URL:
```bash
http://12.2.2.57:3000
```

**Note:** For local development only (viewing on your own computer), you can use `NEXT_PUBLIC_API_URL=http://localhost:8000` in your `.env.local` file instead.