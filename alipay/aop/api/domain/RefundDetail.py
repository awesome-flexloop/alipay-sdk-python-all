#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RefundRoyaltyInfo import RefundRoyaltyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RefundDetail(AlipayModel):
    refund_amount: Optional[str] = None
    refund_memo: Optional[str] = None
    refund_royaltys: Optional[List[RefundRoyaltyInfo]] = None
    refund_suppl_amount: Optional[str] = None
    refund_suppl_memo: Optional[str] = None
    trade_no: Optional[str] = None
