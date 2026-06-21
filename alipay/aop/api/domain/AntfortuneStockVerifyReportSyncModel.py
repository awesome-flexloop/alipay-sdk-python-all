#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.StockVerifyRecord import StockVerifyRecord
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneStockVerifyReportSyncModel(AlipayModel):
    record_list: Optional[List[StockVerifyRecord]] = None
    rule_id: Optional[str] = None
