#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DtBankBudgetConfigInfo import DtBankBudgetConfigInfo
from alipay.aop.api.domain.DtBankBudgetRealTimeInfo import DtBankBudgetRealTimeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DtBankBudgetInfo(AlipayModel):
    budget_config_info: Optional[DtBankBudgetConfigInfo] = None
    budget_real_time_info: Optional[DtBankBudgetRealTimeInfo] = None
