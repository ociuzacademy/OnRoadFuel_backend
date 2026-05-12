from rest_framework import serializers
from onroadfuelapi.models import*
from onroadfuels.models import*

class UserRegisterSerializer(serializers.ModelSerializer):
	class Meta:
		model=tb_user_register
		fields='__all__'

class FuelRegisterSerializer(serializers.ModelSerializer):
	class Meta:
		model=tb_fuel_register
		fields='__all__'

class ProdectSerializer(serializers.ModelSerializer):
	class Meta:
		model=tb_add_prdct
		fields='__all__'

class BuyProdectSerializer(serializers.ModelSerializer):
	class Meta:
		model=tb_buy_prdct
		fields='__all__'

class OrderListSerializer(serializers.ModelSerializer):
    class Meta:
        model = tb_buy_prdct
        fields = ['id', 'type', 'price' ,'date', 'time']		
	
# class LocationSerializer(serializers.ModelSerializer):
# 	class Meta:
# 		model=tb_location
# 		fields='__all__'

# class FuelLocationSerializer(serializers.ModelSerializer):
# 	class Meta:
# 		model=tb_fuel_location
# 		fields='__all__'


class UserLocationUpdateSerializer(serializers.ModelSerializer):
	class Meta:
		model=tb_user_register
		fields=('usr_loc',)
		
class FuelLocationUpdateSerializer(serializers.ModelSerializer):
	class Meta:
		model=tb_fuel_register
		fields=('fuel_loc',)
		
class DeliveryStatusSerializer(serializers.ModelSerializer):
	class Meta:
		model=tb_buy_prdct
		fields=('dlvry_status',)
		
# class DeliveryCompletedSerializer(serializers.ModelSerializer):
# 	class Meta:
# 		model=tb_booking
# 		fields=('dlvry_cmpltd',)


