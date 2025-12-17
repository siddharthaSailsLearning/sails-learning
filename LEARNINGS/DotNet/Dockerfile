FROM alpine/git AS source_code_puller
WORKDIR /Application
RUN git clone https://github.com/EswarSaiVeera/NZWalks.git .

FROM mcr.microsoft.com/dotnet/sdk:8.0 AS build
WORKDIR /Application

COPY --from=source_code_puller /Application/ .

# RUN echo "CREATE DATABASE NZWalksDB; GO" > Application/sql-init.sql

RUN pwd

RUN echo "CREATE DATABASE NZWalksDB; GO" > /usr/config/setup/sql-init.sql

RUN dotnet restore NZWalks.sln
RUN dotnet publish NZWalks.API/NZWalks.API.csproj -c Release -o out

FROM mcr.microsoft.com/dotnet/aspnet:8.0
WORKDIR /Application

COPY --from=build /Application/out .

EXPOSE 8080

ENTRYPOINT ["dotnet", "NZWalks.API.dll"]
