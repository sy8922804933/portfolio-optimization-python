import numpy as np
from scipy.optimize import minimize

def portfolio_return(weights,mean_returns):
    return mean_returns@weights

def portfolio_volatility(weights,cov_matrix):
    return np.sqrt(weights.T@cov_matrix@weights)

def optimize_min_vol(returns):
    mean_returns=returns.mean()*252
    cov_matrix=returns.cov()*252
    num_assets=len(mean_returns)
    init_guess=np.ones(num_assets)/num_assets

    bounds=tuple((0,1) for _ in range(num_assets))
    constraints=({'type':'eq',
                   'fun':lambda x:np.sum(x)-1})

    result= minimize(
            portfolio_volatility,
            init_guess,
            args=(cov_matrix,),
            method='SLSQP',
            bounds=bounds,
            constraints=constraints)
    return result


    
def optimize_max_sharpe(returns, risk_free_rate=0.06):
     mean_returns=returns.mean()*252
     cov_matrix=returns.cov()*252
     num_assets = len(mean_returns)
     init_guess = np.ones(num_assets) / num_assets

     bounds = tuple((0, 1) for _ in range(num_assets))
     constraints = ({'type':'eq', 
                    'fun':lambda x:np.sum(x)-1})
    
     def negative_sharpe(weights):
      ret = portfolio_return(weights, mean_returns)
      vol = portfolio_volatility(weights, cov_matrix)
      return -(ret - risk_free_rate) / vol

     result = minimize(
        negative_sharpe,
        init_guess,
        method='SLSQP',
        bounds=bounds,
        constraints=constraints)
     return result