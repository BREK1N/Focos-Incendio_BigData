import csv
import datetime
from django.core.management.base import BaseCommand, CommandError
from incendios.models import FocoIncendio
from django.utils.dateparse import parse_datetime

class Command(BaseCommand):
    help = 'Importa focos de incêndio de um arquivo CSV pesado usando bulk_create em lotes.'

    def add_arguments(self, parser):
        parser.add_argument('caminho_csv', type=str, help='O caminho completo para o arquivo CSV.')

    def handle(self, *args, **options):
        caminho_arquivo = options['caminho_csv']
        
        # Define o tamanho do lote. Ajuste conforme a memória do seu servidor.
        # 5000 é um número razoável.
        TAMANHO_LOTE = 5000
        
        lote = []
        contador_total = 0
        contador_lote = 0

        self.stdout.write(self.style.NOTICE(f'Iniciando importação de {caminho_arquivo}...'))

        try:
            with open(caminho_arquivo, mode='r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                
                for row in reader:
                    try:
                        # 1. Limpeza e Conversão de Dados
                        
                        # Converte data_hora
                        data_hora_obj = parse_datetime(row['DataHora'])
                        if not data_hora_obj:
                            # Tenta outro formato se o parse_datetime falhar
                            data_hora_obj = datetime.datetime.strptime(row['DataHora'], '%Y/%m/%d %H:%M:%S')

                        # Trata o valor -999.0 para RiscoFogo
                        risco_fogo_val = float(row['RiscoFogo'])
                        if risco_fogo_val == -999.0:
                            risco_fogo_val = None

                        # 2. Cria o objeto em memória (sem salvar no banco ainda)
                        foco = FocoIncendio(
                            data_hora=data_hora_obj,
                            satelite=row['Satelite'],
                            pais=row['Pais'],
                            estado=row['Estado'],
                            municipio=row['Municipio'],
                            bioma=row['Bioma'],
                            dia_sem_chuva=int(row['DiaSemChuva']),
                            precipitacao=float(row['Precipitacao']),
                            risco_fogo=risco_fogo_val,
                            frp=float(row['FRP']),
                            latitude=float(row['Latitude']),
                            longitude=float(row['Longitude'])
                        )
                        lote.append(foco)
                        contador_lote += 1
                        contador_total += 1

                        # 3. Salva o Lote no Banco de Dados
                        if contador_lote >= TAMANHO_LOTE:
                            FocoIncendio.objects.bulk_create(lote)
                            self.stdout.write(self.style.SUCCESS(f'Importado lote de {len(lote)} registros. Total: {contador_total}'))
                            lote = [] # Limpa o lote
                            contador_lote = 0

                    except Exception as e:
                        self.stdout.write(self.style.WARNING(f'Erro ao processar linha {contador_total + 1}: {e}. Linha: {row}'))
                
                # 4. Salva o último lote (que pode ser menor que TAMANHO_LOTE)
                if lote:
                    FocoIncendio.objects.bulk_create(lote)
                    self.stdout.write(self.style.SUCCESS(f'Importado lote final de {len(lote)} registros.'))

            self.stdout.write(self.style.SUCCESS(f'Importação concluída! Total de {contador_total} registros importados.'))

        except FileNotFoundError:
            raise CommandError(f'Arquivo "{caminho_arquivo}" não encontrado.')
        except Exception as e:
            raise CommandError(f'Um erro ocorreu: {e}')
