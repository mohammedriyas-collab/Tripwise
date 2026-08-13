from django.shortcuts import render,get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication,permissions
from rest_framework.response import Response
from rest_framework import serializers
# Create your views here.
from tripmaster.serializers import UserSerializer,TripSerializer,TripMemberSerializer
from tripmaster.models import Trip,User,TripMember
from tripmaster.permissions import OwnerOnly

class SignUp(APIView):

    def post(self,request):

        form_data=request.data

        serilaizer_instance = UserSerializer(data=form_data)

        if serilaizer_instance.is_valid():

            serilaizer_instance.save()

            return Response(data=serilaizer_instance.data)

        else:

            return Response(data=serilaizer_instance.errors)


class TripListCreateView(APIView):

    authentication_classes=[authentication.BasicAuthentication]

    permission_classes=[permissions.IsAuthenticated]

    def get(self,request):

        qs= Trip.objects.filter(created_by=request.user)

        serializer_instance = TripSerializer(qs,many=True)

        return Response(data=serializer_instance.data)


    def post(self,request):

        form_data=request.data

        serializer_insatance = TripSerializer(data=form_data)

        if serializer_insatance.is_valid():

            serializer_insatance.save(created_by=request.user)

            return Response(data=serializer_insatance.data)
        else:

            return Response(data=serializer_insatance.errors)


class TriRetriveUpdateDeletView(APIView):

    authentication_classes=[authentication.BasicAuthentication]

    permission_classes=[OwnerOnly]

    def get(self,request,pk):

        trip_object= get_object_or_404(Trip,id=pk)

        self.check_object_permissions(request,trip_object)


        serializer_instance = TripSerializer(trip_object)

        return Response(data=serializer_instance.data)




    def put(self,request,pk):

        trip_object = get_object_or_404(Trip,id=pk)
        self.check_object_permissions(request,trip_object) # => it check the permission is aalowed on the object : If any permission check fails, DRF automatically raises a PermissionDenied (HTTP 403) error.


        form_data=request.data

        serilaizer_insatance = TripSerializer(data=form_data,instance=trip_object)

        if serilaizer_insatance.is_valid():

            serilaizer_insatance.save()

            return Response(data=serilaizer_insatance.data)

        else:
            return Response(data= serilaizer_insatance.errors)


    def delete(self,request,pk):

        trip_object=get_object_or_404(Trip,id=pk)
        self.check_object_permissions(request,trip_object)

        trip_object.delete()

        return Response(data={"messagee":"deleted....."})


class AddMemebrView(APIView):

    authentication_classes = [authentication.BasicAuthentication]

    permission_classes=[permissions.IsAuthenticated]

    def post(self,request,pk):

        tripd_id = pk
        trip_object = get_object_or_404(Trip,id=tripd_id)

        form_data=request.data #{member:3}


        serializer_instance =TripMemberSerializer(data=form_data)

        if serializer_instance.is_valid():

            serializer_instance.save(trip=trip_object)

            return Response(data=serializer_instance.data)
        else:
            return Response(data=serializer_instance.errors)
        




    

        






        
