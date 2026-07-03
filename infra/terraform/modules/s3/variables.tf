variable "bucket_name"    { type = string }
variable "versioning"     { type = bool, default = true }
variable "retention_days" { type = number, default = 365 }
