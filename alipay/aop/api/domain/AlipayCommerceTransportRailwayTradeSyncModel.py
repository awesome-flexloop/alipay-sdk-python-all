#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportRailwayTradeSyncModel(AlipayModel):
    biz_date: Optional[str] = None
    data_version: Optional[str] = None
    ext_param: Optional[str] = None
    open_id: Optional[str] = None
    order_amount: Optional[str] = None
    order_total_amount: Optional[str] = None
    order_total_num: Optional[str] = None
    out_trade_no: Optional[str] = None
    request_id: Optional[str] = None
    seller_id: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
