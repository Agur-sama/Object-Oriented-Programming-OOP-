from investment import InvestmentAccount

ia = InvestmentAccount()

ia.open_investment("INV-01", 10000)
ia.open_investment("INV-02", 7000)

ia.open_investment("INV-01", 5000)

ia.invest_more("INV-01", 2000)

ia.withdraw_profit("INV-02", 1500)

ia.check_investment_balance("INV-01")
ia.check_investment_balance("INV-02")

ia.withdraw_profit("INV-02", 6000)

ia.check_investment_balance("INV-99")
