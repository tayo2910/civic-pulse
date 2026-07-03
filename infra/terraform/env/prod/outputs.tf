output "vpc_id"    { value = module.networking.vpc_id }
output "rds_endpoint" { value = module.rds.endpoint }
output "s3_bucket" { value = module.s3.bucket_id }
output "eks_cluster" { value = module.eks.cluster_id }
