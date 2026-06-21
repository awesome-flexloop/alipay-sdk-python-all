#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TuitionRefundRoyaltyInfo import TuitionRefundRoyaltyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RefundPaidDetail(AlipayModel):
    plan_id: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_royalty_info_list: Optional[List[TuitionRefundRoyaltyInfo]] = None
