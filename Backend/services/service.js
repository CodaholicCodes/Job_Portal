const { default: axios } = require("axios");
const fs = require('fs');
const FormData = require('form-data');
exports.sendToFastAPI = async (resumePath,job_desc) => {
    const formData = new FormData();
    formData.append('file',fs.createReadStream(resumePath));
    formData.append('job_desc',job_desc); 
    try {
        const response = await axios.post('http://127.0.0.1:8000/parse-resume', formData, {
            headers: formData.getHeaders()
        }
        );
        console.log("Response from FastAPI :", response.data);
        return response.data;
    } catch (err) {
        console.log("Error in sending file ");
  }
console.log("Resume Path :", resumePath);
}