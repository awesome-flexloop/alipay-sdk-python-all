#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RefundRoyaltyResult(AlipayModel):
    ori_trans_in: Optional[str] = None
    ori_trans_out: Optional[str] = None
    refund_amount: Optional[str] = None
    result_code: Optional[str] = None
    royalty_type: Optional[str] = None
    trans_in: Optional[str] = None
    trans_in_email: Optional[str] = None
    trans_out: Optional[str] = None
    trans_out_email: Optional[str] = None
