const express=require('express');
const userRouter = require('./routers/userRouter');
const app = express();
const cors = require('cors');
const bodyparser = require('body-parser');
app.use(express.json());
app.use(bodyparser.urlencoded({ extended: true }));
app.use(bodyparser.json());
app.use(cors());
app.use(userRouter);
app.use((req, res, next) => {
    console.log("Request : ", req.url, " ", req.method);
    next();
})
app.get('/', (req, res, next) => {
    res.send(`<h1>Welcome Prabhu</h1>`);
})
const PORT = 3001;
app.listen(PORT, () => {
    console.log(`Server is running at http://localhost:${PORT}`);
});
