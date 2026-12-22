

from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Event, Reservation
from .serializers import EventSerializer, ReservationSerializer


class EventViewSet(viewsets.ModelViewSet):

    serializer_class = EventSerializer

    # Supports GET, POST, PUT and DELETE
    http_method_names = ['get', 'post', 'put', 'delete', 'head', 'options']

    def get_queryset(self):

        queryset = Event.objects.all()

        # Filter events by status
        status_param = self.request.query_params.get('status')

        if status_param:
            queryset = queryset.filter(status=status_param)

        # Filter events by venue
        venue_param = self.request.query_params.get('venue')

        if venue_param:
            queryset = queryset.filter(
                venue__icontains=venue_param
            )

        return queryset


class ReservationViewSet(viewsets.ModelViewSet):

    serializer_class = ReservationSerializer

    # Supports GET and POST only, including custom cancel POST action
    http_method_names = ['get', 'post', 'head', 'options']

    def get_queryset(self):

        queryset = Reservation.objects.all()

        # Filter reservations by event ID
        event_id = self.request.query_params.get('event_id')

        if event_id:
            queryset = queryset.filter(event_id=event_id)

        return queryset

    # Cancel reservation
    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):

        reservation = self.get_object()

        if reservation.status == 'cancelled':
            return Response(
                {'error': 'Already cancelled.'},
                status=400
            )

        # Restore seats to the event
        event = reservation.event

        event.available_seats += reservation.seats_reserved
        event.save()

        # Update reservation status
        reservation.status = 'cancelled'
        reservation.save()

        return Response(
            self.get_serializer(reservation).data
        )



# from rest_framework import viewsets
# from rest_framework.decorators import action
# from rest_framework.response import Response

# from .models import Event, Reservation
# from .serializers import EventSerializer, ReservationSerializer


# class EventViewSet(viewsets.ModelViewSet):

#     serializer_class = EventSerializer

#     def get_queryset(self):

#         queryset = Event.objects.all()

#         status_param = self.request.query_params.get('status')
#         venue_param = self.request.query_params.get('venue')

#         if status_param:
#             queryset = queryset.filter(status=status_param)

#         if venue_param:
#             queryset = queryset.filter(
#                 venue__icontains=venue_param
#             )

#         return queryset


# class ReservationViewSet(viewsets.ModelViewSet):

#     serializer_class = ReservationSerializer

#     def get_queryset(self):

#         queryset = Reservation.objects.all()

#         event_id = self.request.query_params.get('event_id')

#         if event_id:
#             queryset = queryset.filter(event_id=event_id)

#         return queryset

#     @action(detail=True, methods=['post'])
#     def cancel(self, request, pk=None):

#         reservation = self.get_object()

#         if reservation.status == 'cancelled':
#             return Response(
#                 {'error': 'Already cancelled.'},
#                 status=400
#             )

#         reservation.event.available_seats += reservation.seats_reserved

#         reservation.event.save()

#         reservation.status = 'cancelled'

#         reservation.save()

#         return Response(self.get_serializer(reservation).data)
