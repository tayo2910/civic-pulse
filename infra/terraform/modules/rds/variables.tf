variable "name"            { type = string }
variable "vpc_id"          { type = string }
variable "subnet_ids"      { type = list(string) }
variable "allowed_cidrs"   { type = list(string), default = ["10.0.0.0/8"] }
variable "instance_class"  { type = string, default = "db.t4g.micro" }
variable "allocated_storage" { type = number, default = 20 }
variable "username"        { type = string, default = "civicpulse" }
variable "password"        { type = string, sensitive = true }
variable "backup_retention" { type = number, default = 7 }
variable "skip_final_snapshot" { type = bool, default = false }
