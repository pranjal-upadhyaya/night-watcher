from pydantic_settings import BaseSettings, SettingsConfigDict

class MonitorDeamonConfig(BaseSettings):
    pid_file: str
    log_file: str

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=False
    )


monitor_daemon_config = MonitorDeamonConfig()