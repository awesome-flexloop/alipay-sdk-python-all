#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InStockStuffInfo import InStockStuffInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiSalesKbassetStuffLogisticsinstockSyncModel(AlipayModel):
    close_date: Optional[str] = None
    erp_code: Optional[str] = None
    erp_order_type: Optional[str] = None
    express_company_code: Optional[str] = None
    express_no: Optional[str] = None
    item_infos: Optional[List[InStockStuffInfo]] = None
    receipt_id: Optional[str] = None
    request_id: Optional[str] = None
    warehouse_code: Optional[str] = None
