#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DesignatedDriverInfo import DesignatedDriverInfo
from alipay.aop.api.domain.OrderBillReq import OrderBillReq
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportDaijiaOrderstatusSyncModel(AlipayModel):
    bill: Optional[OrderBillReq] = None
    driver_info: Optional[DesignatedDriverInfo] = None
    open_id: Optional[str] = None
    order_category: Optional[str] = None
    order_id: Optional[str] = None
    order_status: Optional[str] = None
    order_supply_name: Optional[str] = None
    out_order_no: Optional[str] = None
    user_id: Optional[str] = None
