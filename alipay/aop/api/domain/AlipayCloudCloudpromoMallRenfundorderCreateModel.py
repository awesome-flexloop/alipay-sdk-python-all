#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoMallRenfundorderCreateModel(AlipayModel):
    biz_claim_type: Optional[str] = None
    goods_status: Optional[str] = None
    order_line_id: Optional[str] = None
    reason_text_id: Optional[str] = None
    refund_count: Optional[str] = None
    refund_fee: Optional[str] = None
