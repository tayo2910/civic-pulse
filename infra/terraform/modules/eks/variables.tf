variable "name"            { type = string }
variable "vpc_id"          { type = string }
variable "subnet_ids"      { type = list(string) }
variable "k8s_version"     { type = string, default = "1.30" }
variable "instance_types"  { type = list(string), default = ["t3.medium"] }
variable "node_desired"    { type = number, default = 2 }
variable "node_min"        { type = number, default = 1 }
variable "node_max"        { type = number, default = 5 }
