# Terraform: cloud resources as code. Review plan before apply.
terraform { required_providers { aws = { source = "hashicorp/aws" } } }
resource "aws_s3_bucket" "raw" { bucket = "hari-sales-raw-data" }
# Snowflake warehouse/database/roles would be defined here in a real cloud project.
