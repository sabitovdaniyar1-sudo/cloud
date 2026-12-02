terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {
  host = "npipe:////./pipe/docker_engine"
}

variable "student_id" {
  type = string
}

resource "docker_image" "nginx" {
  name         = "nginx:latest"
  keep_locally = false
}

resource "docker_container" "lab12" {
  name  = "lab12-${var.student_id}"
  image = docker_image.nginx.image_id
  ports {
    internal = 80
    external = 8082
  }
}

output "container_name" {
  value = docker_container.lab12.name
}