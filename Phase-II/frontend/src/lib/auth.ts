import { betterAuth } from "better-auth";
import { nextCookies } from "better-auth/next-js";

export const auth = betterAuth({
    database: {
        provider: "postgresql",
        url: process.env.NEON_DATABASE_URL as string,
    },
    emailAndPassword: {
        enabled: true,
    },
    plugins: [
        nextCookies()
    ],
    secret: process.env.BETTER_AUTH_SECRET,
});
