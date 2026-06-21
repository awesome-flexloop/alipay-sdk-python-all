#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OutStockStuffInfo import OutStockStuffInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiSalesKbassetStuffLogisticsoutstockSyncModel(AlipayModel):
    actual_ship_date_time: Optional[str] = None
    erp_order: Optional[str] = None
    erp_order_type: Optional[str] = None
    express_company_code: Optional[str] = None
    express_company_name: Optional[str] = None
    ext_info: Optional[str] = None
    item_infos: Optional[List[OutStockStuffInfo]] = None
    request_id: Optional[str] = None
    return_tracking: Optional[str] = None
    shipment_id: Optional[str] = None
    way_bill_no: Optional[str] = None
