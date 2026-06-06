# 接口自动化测试框架

## 1. 项目架构

本项目采用分层设计，实现数据驱动与逻辑解耦：

| 目录 | 职责 |
| :--- | :--- |
| **base/** | 核心引擎层。负责 YAML 解析、动态参数替换、请求封装及响应提取。 |
| **common/** | 基础组件层。提供 HTTP 请求、多数据库连接（MySQL/Redis/Mongo）、断言工具及日志模块。 |
| **conf/** | 配置管理层。管理全局环境变量、数据库地址及报告类型设置。 |
| **data/** | 数据存储层。存放 YAML 用例、CSV 测试数据及 SQL 模板。 |
| **testcase/** | 业务测试层。基于 pytest 组织的测试用例集合，支持单接口与业务场景串联。 |
| **report/** | 报告输出层。集成 Allure 可视化报告及 TMReport。 |

## 2. 核心技术栈

*   **测试框架**: `pytest` + `allure-pytest`
*   **HTTP 客户端**: `requests`
*   **数据处理**: `PyYAML`, `jsonpath`, `pandas`
*   **数据库支持**: `pymysql`, `redis`, `pymongo`, `clickhouse-sqlalchemy`

## 3. 运行说明

1.  **环境准备**: 
    ```bash
    pip install -r requirements.txt
    ```
2.  **配置修改**: 
    复制 `conf/config.ini.example` 为 `conf/config.ini` 并填入实际环境信息。
3.  **执行测试**: 
    ```bash
    python run.py
    ```

## 4. 关键特性

*   **动态参数化**: 支持 `${func()}` 语法调用 `debugtalk.py` 中的自定义函数。
*   **接口关联**: 自动提取响应数据至 `extract.yaml`，供后续接口引用。
*   **多维断言**: 支持响应文本、JSON 结构、数据库状态等多种断言模式。
