FROM maven:3.9-eclipse-temurin-21

ARG GG_VERSION=v1.5.2
WORKDIR /usr/app

RUN apt-get update \
 && apt-get install -y wget \
 && wget -q -O gg.deb https://github.com/grft-dev/graftcode-gateway/releases/download/${GG_VERSION}/gg_linux_amd64.deb \
 && dpkg -i gg.deb \
 && rm -rf gg.deb /var/lib/apt/lists/*

COPY pom.xml .
COPY src src
RUN mvn -q package

EXPOSE 80 81
CMD ["gg", "--modules", "/usr/app/target/product-prototype-0.1.0.jar"]
