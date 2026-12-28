// File xác minh Google Search Console: trả thẳng nội dung, không chuyển hướng.
export const onRequest = () => new Response('google-site-verification: googlef4425411d8915329.html', { headers: { 'content-type': 'text/html; charset=utf-8' } });
