from pprint import pprint
import qlib
import pandas as pd
from qlib.utils.time import Freq
from qlib.utils import flatten_dict
from qlib.backtest import backtest, executor
from qlib.contrib.evaluate import risk_analysis
from qlib.contrib.strategy import TopkDropoutStrategy

# 初始化 Qlib


# 定义基准指数
CSI300_BENCH = "SH000300"

# 定义频率为日频
FREQ = "day"

# 配置策略
STRATEGY_CONFIG = {
    "topk": 50,
    "n_drop": 5,
    "signal": pred_score,
}

# 配置执行器
EXECUTOR_CONFIG = {
    "time_per_step": "day",              # 每日交易
    "generate_portfolio_metrics": True,  # 生成组合指标
}

# 配置回测参数
backtest_config = {
    "start_time": "2017-01-01",
    "end_time": "2020-08-01",
    "account": 100000000,                # 初始资金 1 亿
    "benchmark": CSI300_BENCH,
    "exchange_kwargs": {
        "freq": FREQ,
        "limit_threshold": 0.095,        # 涨跌停限制 9.5%
        "deal_price": "close",           # 使用收盘价成交
        "open_cost": 0.0005,             # 买入成本 0.05%
        "close_cost": 0.0015,            # 卖出成本 0.15%
        "min_cost": 5,                   # 最低交易费用 5 元
    },
}

# 创建策略对象
strategy_obj = TopkDropoutStrategy(**STRATEGY_CONFIG)

# 创建执行器对象
executor_obj = executor.SimulatorExecutor(**EXECUTOR_CONFIG)

# 执行回测
portfolio_metric_dict, indicator_dict = backtest(
    executor=executor_obj,
    strategy=strategy_obj,
    **backtest_config
)

# 提取日频分析结果
analysis_freq = "{0}{1}".format(*Freq.parse(FREQ))
report_normal, positions_normal = portfolio_metric_dict.get(analysis_freq)

# 风险分析
analysis = dict()
analysis["excess_return_without_cost"] = risk_analysis(
    report_normal["return"] - report_normal["bench"], freq=analysis_freq
)
analysis["excess_return_with_cost"] = risk_analysis(
    report_normal["return"] - report_normal["bench"] - report_normal["cost"], freq=analysis_freq
)

# 展平分析结果
analysis_df = pd.concat(analysis)
analysis_dict = flatten_dict(analysis_df["risk"].unstack().T.to_dict())

# 打印分析结果
pprint(f"The following are analysis results of benchmark return({analysis_freq}).")
pprint(risk_analysis(report_normal["bench"], freq=analysis_freq))
pprint(f"The following are analysis results of the excess return without cost({analysis_freq}).")
pprint(analysis["excess_return_without_cost"])
pprint(f"The following are analysis results of the excess return with cost({analysis_freq}).")
pprint(analysis["excess_return_with_cost"])