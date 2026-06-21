#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankFinancialplatformBudgetConsumedamountBatchqueryModel(AlipayModel):
    biz_uk_ids: Optional[str] = None
    ns: Optional[str] = None
