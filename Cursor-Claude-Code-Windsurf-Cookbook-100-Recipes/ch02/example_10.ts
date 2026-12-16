import pino from 'pino';

export const logger = pino({
  level: process.env.LOG_LEVEL ?? 'info',
  base: { service: 'pulseledger-web' },
  redact: {
    paths: ['req.headers.authorization', '*.password', '*.apiKey', '*.email'],
    censor: '[REDACTED]',
  },
});
