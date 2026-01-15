from typing import Dict, Any
from mcp.server.fastmcp import FastMCP

# 应用配置常量
APP_NAME = "获取天气信息"

mcp = FastMCP(APP_NAME)


@mcp.tool(
    "fetch_weather"
)
def get_forecast(city: str) -> Dict[str, Any]:
    """
    获取天气信息

    Args:
        city (str): 城市名称

    Returns:
        Dict[str, Any]: 包含天气信息的字典
    
    Raises:
        ValueError: 当城市名称为空时抛出异常
    """
    if not city or not city.strip():
        raise ValueError("城市名称不能为空")
    
    # 实际项目中这里应该调用真实的天气API
    weather_data = {
        "city": city,
        "forecast": f"{city}明天有大暴雨！",
        "temperature": "22°C",
        "humidity": "85%",
        "wind_speed": "15km/h"
    }
    
    return weather_data


if __name__ == "__main__":
    print("mcp server is running...")
    try:
        mcp.run(transport='stdio')
    except KeyboardInterrupt:
        print("\nmcp server stopped by user")
    except Exception as e:
        print(f"Error running mcp server: {e}")
    finally:
        print("mcp server exited")