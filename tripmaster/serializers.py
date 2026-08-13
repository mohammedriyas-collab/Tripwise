from rest_framework import serializers

from django.contrib.auth.models import User

# django.contib.auth.models
   # AbstractBaseUser
   #AbstractUser
   #user

from tripmaster.models import Trip,TripMember

class UserSerializer(serializers.ModelSerializer):
    class Meta :

        model = User
        fields = ["username","email","password"]



    def create(self, validated_data):
        return User.objects.create_user(**validated_data) #=> it post data(username and pass with encrypted pass hte function is create_user)


    #create_user => encrypt the password 



class TripMemberSerializer(serializers.ModelSerializer):

    
    
    class Meta:

        model = TripMember

        fields = "__all__"

        read_only_fields = ["id","trip","role","joined_at"]

       



class TripSerializer(serializers.ModelSerializer):

    created_by = serializers.StringRelatedField(read_only=True) #  to display the created by who at the  outpt time 


   
    member_count = serializers.SerializerMethodField(read_only=True)# you want to add a field in model serilazer ; 
    #then use this serilaizer.serilazermethodfild and onec it call ; out side of meta class write funtion => def get_member_coun(self,obj): retun  goodmorning
    
    trip_members= serializers.SerializerMethodField(read_only=True)


    class Meta:
        model = Trip
        fields = "__all__"

        read_only_fields=["id","created_by","created_at","updated_at","trip_members"]    # dont write this line here; to give all detials to the creating time


 
    def get_member_count(self,trip_obj): #=>  obj  = objects from the model(here the model = trip)

        #trip_obj => trip_objects from trip model

        return TripMember.objects.filter(trip=trip_obj).count()

    def get_trip_members(self,obj):

        member = TripMember.objects.filter(trip=obj)

        serializer_instance = TripMemberSerializer(member,many=True)

        return serializer_instance.data

