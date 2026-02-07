# Пресметка на месечна рата за кредит

try:

  # Износ на кредитот (денари)
  glavnina = float(input("Внесете го износот на кредитот (во денари):  "))

  # Годишна каматна стапка (%)
  god_kamatna_stapka = float(input("Внесете ја годишната каматна стапка (во %): "))

  # Период на отплата (во месеци)
  period_na_otplata = int(input("Внесете го периодот на отплата (во месеци): "))


  if glavnina <= 0 or god_kamatna_stapka < 0 or period_na_otplata <= 0:
     print("Грешка: внесените вредности мора да бидат позитивни броеви.")
     exit()


  print("\n РЕЗУЛТАТИ:\n")

  # Пресметка на каматата за една година
  godishna_kamata = (glavnina * god_kamatna_stapka) / 100

  # Пресметка на каматата за еден месец
  mesechna_kamata = godishna_kamata / 12

  # Пресметка на вкупната отплата за сите месеци
  site_meseci = glavnina + (period_na_otplata * mesechna_kamata)
  print(f"Пресметка на вкупниот износ на отплата за сите {period_na_otplata} месеци: {site_meseci:.4f} денари.")

  # Пресметка на месечна рата
  mesecna_rata = site_meseci / period_na_otplata
  print(f"Пресметка на месечната рата: {mesecna_rata:.4f} денари.\n")

except ValueError:
  print("Грешка: мора да внесете броеви (не букви или симболи).")