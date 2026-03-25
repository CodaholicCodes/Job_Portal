const express = require('express');
const userRouter = express.Router();
const multer = require('multer');
const userController = require('../controllers/userController');
const storage = multer.diskStorage({
    destination: function (req, file, cb) {
        cb(null,'uploads/')
    },
    filename: function (req, file, cb) {
        
        const suffix =file.originalname;
        cb(null,suffix)
    }
})
const upload = multer({ storage:storage });

userRouter.post('/upload-resume', upload.single('resume'),userController.resumeParser);

module.exports = userRouter;
