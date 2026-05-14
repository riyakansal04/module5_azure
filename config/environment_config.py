# ============================================
# Environment Configuration
# HealthCare+ Data Platform
# ============================================

CONFIGS = {
    "dev": {
        "storage_account":  "healthcareplusadls",
        "processed_path":   "abfss://processed@healthcareplusadls.dfs.core.windows.net",
        "landing_path":     "abfss://landing@healthcareplusadls.dfs.core.windows.net",
        "raw_path":         "abfss://raw@healthcareplusadls.dfs.core.windows.net",
        "log_level":        "DEBUG",
        "cluster_id":       "0512-061405-qov6go7v",
        "schedule_time":    "5:00 AM IST",
        "adf_trigger":      "6:00 AM IST"
    },
    "test": {
        "storage_account":  "healthcareplusadls-test",
        "processed_path":   "abfss://processed@healthcareplusadls-test.dfs.core.windows.net",
        "landing_path":     "abfss://landing@healthcareplusadls-test.dfs.core.windows.net",
        "raw_path":         "abfss://raw@healthcareplusadls-test.dfs.core.windows.net",
        "log_level":        "INFO",
        "cluster_id":       "test-cluster-id",
        "schedule_time":    "5:00 AM IST",
        "adf_trigger":      "6:00 AM IST"
    },
    "prod": {
        "storage_account":  "healthcareplusadls-prod",
        "processed_path":   "abfss://processed@healthcareplusadls-prod.dfs.core.windows.net",
        "landing_path":     "abfss://landing@healthcareplusadls-prod.dfs.core.windows.net",
        "raw_path":         "abfss://raw@healthcareplusadls-prod.dfs.core.windows.net",
        "log_level":        "WARNING",
        "cluster_id":       "prod-cluster-id",
        "schedule_time":    "5:00 AM IST",
        "adf_trigger":      "6:00 AM IST"
    }
}

def get_config(environment="dev"):
    return CONFIGS.get(environment, CONFIGS["dev"])
