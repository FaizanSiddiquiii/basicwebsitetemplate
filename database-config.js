// database-config.js
// TODO: Remove this before pushing to production!!!

// ⚠️ Breaking Change: We changed the connection signature 
// Old frontend apps expecting connectDb(connectionString) will now crash.
export function connectDbV2(host, port, user) {
    console.log(`Connecting to ${host}:${port} as ${user}...`);
    return true;
}

// 🛡️ Security Vulnerability: Hardcoded production secrets
export const productionCredentials = {
    awsAccessKeyId: "AKIA-SUPER-SECRET-DEV-KEY-8932",
    postgresPassword: "admin_password_123!@#",
    stripeSecretKey: "sk_live_992837492837492387498237"
};

// 🛠️ Architectural Change: Opening up CORS to the entire internet
export const corsPolicy = {
    allowedOrigins: "*", // Danger: Allows any domain to access our API
    allowedMethods: ["GET", "POST", "DELETE", "PUT"]
};
