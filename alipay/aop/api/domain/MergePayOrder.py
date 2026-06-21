#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MergePayOrder(AlipayModel):
    amount: Optional[str] = None
    fail_reason: Optional[str] = None
    fee: Optional[str] = None
    order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    payee_display_account: Optional[str] = None
    payee_display_name: Optional[str] = None
    payee_inst_id: Optional[str] = None
    payee_inst_name: Optional[str] = None
    payee_portrait_id: Optional[str] = None
    payee_type: Optional[str] = None
    remark: Optional[str] = None
    status: Optional[str] = None
    withdraw_delay: Optional[str] = None
