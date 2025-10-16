import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

# ===========================================================================
# =========================== DATA SET GENERATION ===========================
def generate_alarm_dataset(start_year, end_year):
    """
    Generates sample dataset with filling equipment alarms
    
    Parameters:
    -----------
    start_year : int
        Initial year for alarm generation
    end_year : int
        Final year for alarm generation (inclusive)
    
    Return:
    --------
    DataFrame with alarms generated for all months of the specified years
    """
    
    # Validation of years
    if start_year > end_year:
        raise ValueError("O ano inicial deve ser menor ou igual ao ano final")
    
    """
    Sets a “seed” for generating random numbers. 
    This ensures that the same data is generated every time you run the code (reproducibility).
    """
    np.random.seed(42)
    
    # Definition of Alarm Types
    alarm_types = [
        {'name': 'Pressão Baixa', 'severity': 'Alta', 'category': 'Processo'},
        {'name': 'Temperatura Fora do Range', 'severity': 'Crítica', 'category': 'Processo'},
        {'name': 'Falha Sensor Nível', 'severity': 'Média', 'category': 'Sensor'},
        {'name': 'Velocidade Enchimento Baixa', 'severity': 'Média', 'category': 'Processo'},
        {'name': 'Erro Comunicação PLC', 'severity': 'Alta', 'category': 'Elétrico'},
        {'name': 'Vibração Excessiva', 'severity': 'Média', 'category': 'Mecânico'},
        {'name': 'Falha Bomba Dosadora', 'severity': 'Crítica', 'category': 'Mecânico'},
        {'name': 'Porta Aberta Área Estéril', 'severity': 'Crítica', 'category': 'Segurança'},
        {'name': 'Pressão Diferencial Baixa', 'severity': 'Alta', 'category': 'HVAC'},
        {'name': 'Falta de Produto', 'severity': 'Média', 'category': 'Processo'},
        {'name': 'Bloqueio Esteira', 'severity': 'Média', 'category': 'Mecânico'},
        {'name': 'Erro Peso Frasco', 'severity': 'Alta', 'category': 'Qualidade'}
    ]
    
    # Empty list for temporarily storing alarms
    data = []

    # Initial ID alarm
    alarm_id = 1
    
    # Iterate over each year in the range
    for year in range(start_year, end_year + 1):
        # Calculate number of days in the year (considering leap years)
        start_date = datetime(year, 1, 1)
        if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
            days_in_year = 366
        else:
            days_in_year = 365
        
        # Approximately 800 alarms per year (adjustable)
        num_alarms_year = 800
        
        # Internal loop - alarm generation
        for i in range(num_alarms_year):
            # Random selection of alarm type (12 alarm types)
            alarm = alarm_types[np.random.randint(0, len(alarm_types))]
            
            # Random date throughout the year
            days_offset = np.random.randint(0, days_in_year)
            timestamp = start_date + timedelta(days=days_offset)
            
            # Random time
            hour = np.random.randint(0, 24)
            minute = np.random.randint(0, 60)
            timestamp = timestamp.replace(hour=hour, minute=minute)
            
            # Duration based on severity
            if alarm['severity'] == 'Crítica':
                duration = np.random.randint(30, 150)
            elif alarm['severity'] == 'Alta':
                duration = np.random.randint(15, 75)
            else:
                duration = np.random.randint(5, 35)
            
            # Define shift
            if 6 <= hour < 14:
                shift = 'Manhã'
            elif 14 <= hour < 22:
                shift = 'Tarde'
            else:
                shift = 'Noite'
            
            # Add the alarm to the list 
            data.append({
                'id': alarm_id,
                'timestamp': timestamp,
                'alarm_type': alarm['name'],
                'severity': alarm['severity'],
                'category': alarm['category'],
                'duration_min': duration,
                'shift': shift
            })
            
            alarm_id += 1
    
    # DataFrame Creation and Sorting
    df = pd.DataFrame(data)
    df = df.sort_values('timestamp').reset_index(drop=True)
    
    # Reassign sequential IDs after sorting
    df['id'] = range(1, len(df) + 1)
    
    # Add auxiliary columns
    df['year'] = df['timestamp'].dt.year
    df['month'] = df['timestamp'].dt.month
    df['month_name'] = df['timestamp'].dt.strftime('%b')
    df['day_of_week'] = df['timestamp'].dt.dayofweek
    df['day_name'] = df['timestamp'].dt.strftime('%a')
    df['hour'] = df['timestamp'].dt.hour
    df['date'] = df['timestamp'].dt.date
    df['year_month'] = df['timestamp'].dt.strftime('%Y-%m')
    
    return df


# ===========================================================================
# ============================= XLSX GENERATION =============================
def generate_excel_file(first_year, last_year):
    df_alarms_result = generate_alarm_dataset(first_year, last_year)
    print(f"Alarmes gerados: {len(df_alarms_result)}")
    print(f"Período: {df_alarms_result['timestamp'].min()} até {df_alarms_result['timestamp'].max()}")
    
    print()

    # Summary by year and month
    print("Distribuição de alarmes por ano e mês:")
    print(df_alarms_result.groupby(['year', 'month']).size().reset_index(name='count'))

    # Check current directory
    print(f"\nDiretório atual: {os.getcwd()}")

    # Create the ‘data’ folder in the current directory
    data_dir = 'data'
    os.makedirs(data_dir, exist_ok=True)
    print(f"Pasta '{data_dir}' criada/verificada com sucesso")

    # Full file path
    file_name = f'alarmes_filling_{first_year}_{last_year}.xlsx'
    file_path = os.path.join(data_dir, file_name)

    try:
        # Save the file
        df_alarms_result.to_excel(file_path, index=False, engine='openpyxl')
        print(f"✓ Arquivo salvo com sucesso em: {os.path.abspath(file_path)}")
        print(f"✓ Tamanho do arquivo: {os.path.getsize(file_path)} bytes")
    except Exception as e:
        print(f"✗ Erro ao salvar arquivo: {e}")
        print("\nVerifique se você tem a biblioteca openpyxl instalada:")
        print("pip install openpyxl")


# ===========================================================================
# ============================= EXAMPLES OF USE =============================

def main():
    """Função principal do script"""
    # Generate alarms for a single year
    # generate_excel_file(2023, 2023)
    
    # Generate alarms for multiple years (2023 and 2024)
    generate_excel_file(2023, 2024)


if __name__ == '__main__':
    main()

