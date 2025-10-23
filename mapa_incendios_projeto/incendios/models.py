from django.db import models

class FocoIncendio(models.Model):
    """
    Este modelo armazena os dados de um foco de incêndio,
    baseado no CSV fornecido.
    """
    data_hora = models.DateTimeField(
        verbose_name="Data e Hora", 
        help_text="Data e hora da detecção do foco."
    )
    satelite = models.CharField(
        max_length=50, 
        verbose_name="Satélite"
    )
    pais = models.CharField(
        max_length=50, 
        verbose_name="País", 
        db_index=True
    )
    estado = models.CharField(
        max_length=100, 
        verbose_name="Estado", 
        db_index=True # Indexar esta coluna é crucial para performance
    )
    municipio = models.CharField(
        max_length=255, 
        verbose_name="Município", 
        db_index=True # Indexar esta coluna também
    )
    bioma = models.CharField(
        max_length=100, 
        verbose_name="Bioma"
    )
    dia_sem_chuva = models.IntegerField(
        verbose_name="Dias Sem Chuva"
    )
    precipitacao = models.FloatField(
        verbose_name="Precipitação (mm)"
    )
    risco_fogo = models.FloatField(
        verbose_name="Risco de Fogo", 
        null=True, # Vimos -999.0 no CSV, que trataremos como Nulo
        blank=True
    )
    frp = models.FloatField(
        verbose_name="FRP (Energia)"
    )
    latitude = models.FloatField(
        verbose_name="Latitude"
    )
    longitude = models.FloatField(
        verbose_name="Longitude"
    )

    class Meta:
        verbose_name = "Foco de Incêndio"
        verbose_name_plural = "Focos de Incêndio"
        # Indexar lat/lon pode ser útil para queries geoespaciais
        indexes = [
            models.Index(fields=['latitude', 'longitude']),
        ]

    def __str__(self):
        return f"{self.municipio}/{self.estado} em {self.data_hora.strftime('%Y-%m-%d')}"
