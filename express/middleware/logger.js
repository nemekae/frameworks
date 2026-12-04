export const logger = (req, res, next) => {
  const { url, method } = req;
  const time = new Date();
  const msg = `${method}: ${url} - ${time}`;
  console.log(msg);

  next();
};