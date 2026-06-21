#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsIncentivecodeOperationSyncModel(AlipayModel):
    alipay_trade_no: Optional[str] = None
    alipay_trade_status: Optional[str] = None
    incentive_code: Optional[str] = None
    log_ext_info: Optional[str] = None
    logistics_code: Optional[str] = None
    material_type: Optional[str] = None
    operation_dynamic_sales_type: Optional[str] = None
    operation_latitude: Optional[str] = None
    operation_longitude: Optional[str] = None
    operation_open_id: Optional[str] = None
    operation_source: Optional[str] = None
    operation_time: Optional[str] = None
    operation_user_id: Optional[str] = None
    order_no: Optional[str] = None
    pay_finish_url: Optional[str] = None
    pay_url: Optional[str] = None
    waybill_no: Optional[str] = None
