#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneSettleWorkersaasSyncModel(AlipayModel):
    emp_name: Optional[str] = None
    emp_phone: Optional[str] = None
    front_log_no: Optional[str] = None
    license_id: Optional[str] = None
    license_type: Optional[str] = None
    outer_trade_no: Optional[str] = None
    pay_account: Optional[str] = None
    pay_amount: Optional[str] = None
    settle_type: Optional[str] = None
    trade_fail_code: Optional[str] = None
    trade_status: Optional[str] = None
    trade_time: Optional[str] = None
