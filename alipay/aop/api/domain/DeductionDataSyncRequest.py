#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeductionDataSyncRequest(AlipayModel):
    biz_id: Optional[str] = None
    create_time: Optional[str] = None
    deduction_amount: Optional[str] = None
    deduction_fail_reason: Optional[str] = None
    deduction_fail_times: Optional[str] = None
    deduction_invoke_appid: Optional[str] = None
    deduction_order_type: Optional[str] = None
    deduction_plan_id: Optional[str] = None
    deduction_status: Optional[str] = None
    deduction_time: Optional[str] = None
    env: Optional[str] = None
    merchant_pid: Optional[str] = None
    open_id: Optional[str] = None
    order_no: Optional[str] = None
    partner_id: Optional[str] = None
    period: Optional[str] = None
    refund_price: Optional[str] = None
    refund_time: Optional[str] = None
    shop_id: Optional[str] = None
    smid: Optional[str] = None
    trade_no: Optional[str] = None
    update_time: Optional[str] = None
    user_id: Optional[str] = None
