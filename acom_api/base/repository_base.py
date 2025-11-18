from django.db import models, transaction
from django.shortcuts import get_object_or_404

class BaseRepository:
    """Base for repositories """
    model: models.Model

    def get_all(self) -> models.QuerySet:
        """
        Retrieve and return all records from one model

        Returns:
            Queryset: all records of model
        """
        return self.model.objects.all()

    def get_by_pk(self, pk:str) ->  models.Model:
        """
        Retrieve one record by id

        Args:
            pk (string): record id

        Returns:
            models.Model
        """
        return get_object_or_404(self.model, id=pk)
    
    @transaction.atomic
    def create(self, data: dict)-> models.Model:
        """
            Create a record in one model

            Args:
                data: data To save in db

            returns:
                models.Model: created record
        """
        try:
            return self.model.objects.create(**data)
        except Exception as e:
            print(f"An error ocurred in creation: {e}")

    @transaction.atomic
    def update(self, pk:str, data:dict) -> models.Model:
        """retrieve and update one recor

        Args:
            pk (str): id of record to edit
            data (object): data for edit record

        Returns:
            models.Model: edited record
        """
        record = self.get_by_pk(pk)
        for key,value in data.items():
            try:
                setattr(record, key, value)
            except AttributeError:
                continue
        try:
            record.save()
        except Exception as e:
            print(f"An error ocurred in record update: {e}")

    @transaction.atomic
    def delete(self, pk: str):
        """
        Delete a record by pk

        Args:
            pk (str): record id to delete
        """
        try:

            record = self.get_by_pk(pk)
            record.delete()
            return record
        except Exception as e:
            print(f"An error ocurred in record delete: {e}")