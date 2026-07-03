output "cluster_id"   { value = aws_eks_cluster.this.id }
output "cluster_arn"  { value = aws_eks_cluster.this.arn }
output "endpoint"     { value = aws_eks_cluster.this.endpoint }
output "kubeconfig"   { value = aws_eks_cluster.this.certificate_authority[0].data }
