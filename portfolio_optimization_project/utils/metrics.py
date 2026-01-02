
import numpy as np
import pandas as pd

def cagr(returns, periods_per_year=252):
    cumulative=(1+returns).prod()
    n_years=len(returns)/periods_per_year
    return cumulative**(1/n_years)-1

def volatility(returns,periods_per_year=252):
    return returns.std()*np.sqrt(periods_per_year)

def sharperatio(returns,rf=0.06):
    CAGR=cagr(returns)
    vol=volatility(returns)
    return (CAGR-rf)/vol
    
def maxdrawdown(returns):
    cumulative=(1+returns).cumprod()
    peak_return=cumulative.cummax()
    drawdown=(cumulative-peak_return)/peak_return
    return drawdown.min()

    