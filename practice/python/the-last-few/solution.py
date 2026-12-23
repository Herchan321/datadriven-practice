def chunk_list(records, n):
  resultat=[]
  for i in range (0, len(records),n):
    resultat.append(records[i : i + n])
  
  return resultat
