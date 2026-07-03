module "networking" {
  source    = "../../modules/networking"
  name      = "civicpulse-prod"
  cidr_block = "10.1.0.0/16"
  azs       = ["us-east-1a", "us-east-1b", "us-east-1c"]
}

module "s3" {
  source       = "../../modules/s3"
  bucket_name  = "civicpulse-prod-uploads"
  versioning   = true
}

module "rds" {
  source          = "../../modules/rds"
  name            = "civicpulse-prod"
  vpc_id          = module.networking.vpc_id
  subnet_ids      = module.networking.private_subnets
  instance_class  = "db.t4g.large"
  allocated_storage = 100
  password        = var.db_password
  backup_retention = 30
  skip_final_snapshot = false
}

module "eks" {
  source         = "../../modules/eks"
  name           = "civicpulse-prod"
  vpc_id         = module.networking.vpc_id
  subnet_ids     = module.networking.private_subnets
  instance_types = ["t3.large"]
  node_desired   = 3
  node_min       = 2
  node_max       = 10
}
