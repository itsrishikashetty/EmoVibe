var app = angular.module('app', []);

app.controller('appCtrl', ['$scope', function($scope) {
  $scope.cam = true;
  $scope.imgURI = '';

  // Function to take a picture
  $scope.snap = function() {
    Webcam.snap(function(data_uri) {
      console.log('snapped');
      $scope.imgURI = data_uri; // image saved as base64 var
      $scope.cam = false;
      $scope.$apply(); // Apply changes to scope
    });
  }

  $scope.retake = function() {
    $scope.cam = true;
    Webcam.attach('#cam'); // Reattach the webcam when retaking
  }

  // Camera setup
  Webcam.set({
    width: 640,
    height: 480,
    image_format: 'jpeg',
    jpeg_quality: 90
  });

  // Attach the webcam on load
  Webcam.attach('#cam');
}]);
