## README

Please make sure you have already initialized your backend. 

# Getting Started

1. Install NPM
```bash
npm install
```

2. Open CMD and optain your device's IPv4 Address
```bash
ipconfig
```

3. Create .env.local in the frontend folder and paste your IPv4 Address. Replace the example IPv4 Address with your device's IPv4 Address. Make sure the port is 8000. The format should be as shown below
```bash
NEXT_PUBLIC_API_URL=http://12.2.2.57:8000
```

4. Run the development server in frontend folder:
```bash
npm run dev -- --host
```

5. To view the site on your device, search your IP with port :3000
```bash
http://12.2.2.57:3000/
```