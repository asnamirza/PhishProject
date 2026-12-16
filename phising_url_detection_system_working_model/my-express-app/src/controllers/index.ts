import { Request, Response } from 'express';

class IndexController {
    public checkUrl(req: Request, res: Response): void {
        const url = req.body.url;

        // Logic to check if the URL is safe or potentially harmful
        const isSafe = this.isUrlSafe(url);

        res.json({
            url: url,
            safe: isSafe
        });
    }

    private isUrlSafe(url: string): boolean {
        // Placeholder logic for URL safety check
        // In a real application, this would involve more complex checks
        const harmfulPatterns = ['malicious.com', 'phishing.com'];
        return !harmfulPatterns.some(pattern => url.includes(pattern));
    }
}

export default IndexController;