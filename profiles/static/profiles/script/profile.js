document.addEventListener('DOMContentLoaded', function () {
  const fileInput = document.querySelector('input[type="file"]');
  const previewImg = document.querySelector('.img-thumbnail');

  if (fileInput && previewImg) {
    fileInput.addEventListener('change', function (event) {
      const file = event.target.files[0];
      if (file) {
        previewImg.src = URL.createObjectURL(file);
      }
    });
  }
});
