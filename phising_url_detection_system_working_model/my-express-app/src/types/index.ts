export interface Request {
    body: {
        url: string;
    };
}

export interface Response {
    status: (statusCode: number) => Response;
    json: (data: any) => void;
}