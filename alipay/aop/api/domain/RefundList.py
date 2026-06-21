#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DiscountInfos import DiscountInfos
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RefundList(AlipayModel):
    discount_infos: Optional[List[DiscountInfos]] = None
    ext_infos: Optional[str] = None
    out_refund_id: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_discount_amount: Optional[str] = None
    refund_id: Optional[str] = None
    refund_method: Optional[str] = None
