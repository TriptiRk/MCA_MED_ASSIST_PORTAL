from django.shortcuts import render
from rest_framework import generics
from django.contrib.auth import get_user_model
from .serializers import UserSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
#from .models import SymptomRecord
from .serializers import SymptomSerializer
from langchain_ollama import OllamaLLM
#from services.gmap_service import find_nearby_doctors

llm = OllamaLLM(model = "medical-phi3")

User = get_user_model()

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer



class PredictDiseaseView(APIView):
    def post(self, request):
        # Step 1: Validate incoming data
        serializer = SymptomSerializer(data=request.data)
        if serializer.is_valid():
            symptoms = serializer.validated_data['symptoms']
            location = serializer.validated_data['location']
            
            
            # Step 2: Predict disease using LLM
            prompt = f"Patient symptoms: {symptoms}.What is the possible disease and which doctor should they consult?"
            #prompt = """
            #        You are a medical assistant. 
            #        Given the symptoms provided, respond ONLY in a valid JSON format with two keys:
            #        - predicted_disease (string)
            #        - recommended_doctor (string)
#
            #        Do NOT include explanations, markdown, or extra text. 
                    #Example:
#                    {
#                    "predicted_disease": "Influenza",
#                    "recommended_doctor": "General Physician"
#                    }

                #   Symptoms: {symptoms}
                  # """

            model_response = llm.invoke(prompt)
            predicted_disease = model_response
            recommended_doctor = model_response

            # Step 3: Search nearby doctors via Google Maps API
            #doctors_list = find_nearby_doctors(location, recommended_doctor)

            # Step 4: Save to DB
            #record = SymptomRecord.objects.create(
            #    symptoms=symptoms,
            #    predicted_disease=predicted_disease,
            #    recommended_doctor=recommended_doctor
            #)

            # Step 5: Return response to frontend
            return Response({
                "predicted_disease": predicted_disease,
                "recommended_doctor": recommended_doctor,
                "nearby_doctors": "doctors_list"
            }, status=status.HTTP_200_OK)
            
            
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
