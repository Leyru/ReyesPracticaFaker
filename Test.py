from faker import Faker

Leyru = Faker()
print("His name is ",Leyru.name_male(), "he lives in ", Leyru.address(), "he has born in ", Leyru.date_between_dates(),".")
print("His favorite color is ",Leyru.color_name(), "and he works as a",Leyru.job(),"he has a girlfriend, her name is",Leyru.name_female(), "they are so happy together, they met at ",Leyru.company(),"while they were working.")
