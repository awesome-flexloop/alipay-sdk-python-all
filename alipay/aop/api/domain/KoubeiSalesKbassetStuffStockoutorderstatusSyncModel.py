#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.StockShippingStepInfo import StockShippingStepInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiSalesKbassetStuffStockoutorderstatusSyncModel(AlipayModel):
    erp_order: Optional[str] = None
    erp_order_type: Optional[str] = None
    ext_info: Optional[str] = None
    steps: Optional[List[StockShippingStepInfo]] = None
    warehouse_code: Optional[str] = None
    way_bill_no: Optional[str] = None
