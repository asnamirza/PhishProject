import { Router } from 'express';
import { IndexController } from '../controllers';

const router = Router();
const indexController = new IndexController();

export function setRoutes(app) {
    app.use('/check-url', router);
    router.post('/', indexController.checkUrl.bind(indexController));
}