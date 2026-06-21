#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPeZmgoSettleRefundModel(AlipayModel):
    agreement_id: Optional[str] = None
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    memo: Optional[str] = None
    out_request_no: Optional[str] = None
    partner_id: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_type: Optional[str] = None
    withhold_plan_no: Optional[str] = None
