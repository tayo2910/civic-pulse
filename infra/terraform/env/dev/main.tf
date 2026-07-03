module "networking" {
  source    = "../../modules/networking"
  name      = "civicpulse-dev"
  cidr_block = "10.0.0.0/16"
  azs       = ["us-east-1a", "us-east-1b"]
}

module "s3" {
  source       = "../../modules/s3"
  bucket_name  = "civicpulse-dev-uploads"
  versioning   = true
}

module "rds" {
  source          = "../../modules/rds"
  name            = "civicpulse-dev"
  vpc_id          = module.networking.vpc_id
  subnet_ids      = module.networking.private_subnets
  password        = var.db_password
  skip_final_snapshot = true
}

module "eks" {
  source     = "../../modules/eks"
  name       = "civicpulse-dev"
  vpc_id     = module.networking.vpc_id
  subnet_ids = module.networking.private_subnets
}
