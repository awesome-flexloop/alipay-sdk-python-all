#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsTradeEventSyncModel(AlipayModel):
    alipay_trade_no: Optional[str] = None
    expressman_open_id: Optional[str] = None
    expressman_user_id: Optional[str] = None
    incentive_code: Optional[str] = None
    log_ext_info: Optional[str] = None
    logistics_code: Optional[str] = None
    material_type: Optional[str] = None
    only_record: Optional[str] = None
    operation_source: Optional[str] = None
    order_no: Optional[str] = None
    pay_open_id: Optional[str] = None
    pay_user_id: Optional[str] = None
    waybill_no: Optional[str] = None
