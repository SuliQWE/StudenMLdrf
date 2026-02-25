import joblib
from rest_framework import views, status
from rest_framework.response import Response
from .serializers import *





model = joblib.load('student_model.pkl')
scaler = joblib.load('student_scaler.pkl')



class PricePredict(views.APIView):
    def post(self, request):
        instance = StudentPredictSerializer(data=request.data)
        if instance.is_valid():
            data = instance.validated_data
            new_race = data.pop('race_ethnicity')
            race1_or0 = [
                1 if new_race == 'group B' else 0,
                1 if new_race == 'group C' else 0,
                1 if new_race == 'group D' else 0,
                1 if new_race == 'group E' else 0,
            ]

            new_gender = data.pop('gender')
            gender1_or0 = [
                1 if new_gender == 'male' else 0,
            ]

            new_parent = data.pop('parent_education')
            parent1or_0 = [
                1 if new_parent == "bachelor's degree" else 0,
                1 if new_parent == "high school" else 0,
                1 if new_parent == "master's degree" else 0,
                1 if new_parent == "some college" else 0,
                1 if new_parent == "some high school" else 0
            ]

            new_lunch = data.pop('lunch')
            lunch1or_0 = [
                1 if new_lunch == "standard" else 0,
            ]
            new_test = data.pop('test_preparation')
            test1or_0 = [
                1 if new_test == "none" else 0,
            ]
            features = list(data.values()) + race1_or0 + gender1_or0 + parent1or_0 + lunch1or_0 + test1or_0
            scaled_data = scaler.transform([features])
            predict = model.predict(scaled_data)[0]
            return Response({'predict': round(predict)}, status.HTTP_200_OK)
        return Response(instance.errors,status=status.HTTP_400_BAD_REQUEST)
