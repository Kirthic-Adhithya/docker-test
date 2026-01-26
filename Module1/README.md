# Homework 1

Question 1:
```
    docker build -it --entrypoint=bash --rm python:3.13.11-slim
```

After running this command, run this in the iterative container
```
    pip -V
```


Question 2:
```
services:
  pgdatabase:
    image: postgres:18
    environment:
      POSTGRES_USER: "root"
      POSTGRES_PASSWORD: "root"
      POSTGRES_DB: "ny_taxi"
    volumes:
      - "ny_taxi_postgres_data:/var/lib/postgresql"
    ports:
      - "5432:5432"

  pgadmin:
    image: dpage/pgadmin4
    environment:
      PGADMIN_DEFAULT_EMAIL: "admin@admin.com"
      PGADMIN_DEFAULT_PASSWORD: "root"
    volumes:
      - "pgadmin_data:/var/lib/pgadmin"
    ports:
      - "8085:80"



volumes:
  ny_taxi_postgres_data:
  pgadmin_data:
```

### After prepping the database:

Question 3:
```
    select count(*) from public.green_taxi_trips_2025_11 where trip_distance<=1 and 
	cast(lpep_pickup_datetime as date ) >= date('2025-11-01') 
    and 
	cast(lpep_pickup_datetime as date ) < date('2025-12-01');
```

Questtion 4:
```
    select lpep_pickup_datetime from public.green_taxi_trips_2025_11
    where trip_distance<100
    order by trip_distance desc
    limit 1;
```

Question 5:
```
    select z."Zone"
    from (
    select "PULocationID",sum("total_amount") as total
    from public.green_taxi_trips_2025_11
    where cast("lpep_pickup_datetime" as date)=date('2025-11-28')
    group by "PULocationID"
    ) t
    join public.taxi_zones z
    on t."PULocationID" = z."LocationID"
    order by t."total" desc
    limit 1;
```

Question 6:
```
    select z2."Zone"
    from public.green_taxi_trips_2025_11 t
    join public.taxi_zones z
    	on t."PULocationID" = z."LocationID"
    join public.taxi_zones z2
    	on t."DOLocationID"=z2."LocationID"
    where z."Zone" = 'East Harlem North'
    order by t."tip_amount" desc
    limit 1;
```
