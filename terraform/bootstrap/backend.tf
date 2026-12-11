terraform {
  backend "s3" {
    bucket       = "goutham-wisecow-tfstate-787361123180-ap-southeast-2"
    key          = "bootstrap/terraform.tfstate"
    region       = "ap-southeast-2"
    encrypt      = true
    use_lockfile = true
  }
}
