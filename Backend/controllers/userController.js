const axios = require('axios');
const service=require('../services/service')
exports.resumeParser = async (req, res, next) => {
    const resumePath = req.file.path;
    const job_desc=req.body.job_desc;
    const data = await service.sendToFastAPI(resumePath,job_desc);
    console.log("Data from FastAPI :", data);
    res.status(200).json({message:"Resume parsed successfully", data:data});
}