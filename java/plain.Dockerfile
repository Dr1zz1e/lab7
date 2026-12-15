FROM maven:3.8.5-openjdk-17-slim
ARG MAVEN_OPTS
WORKDIR /app
COPY pom.xml ./
COPY src/ ./src/
RUN mvn -B clean package -DskipTests && cp target/*.jar app.jar
EXPOSE 8080
ENTRYPOINT ["java", "-jar", "app.jar"]
