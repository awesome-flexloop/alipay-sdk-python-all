#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustrySalaryRefundQueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    out_refund_no: Optional[str] = None
    participant_id: Optional[str] = None
    participant_type: Optional[str] = None
    product_code: Optional[str] = None
    refund_order_no: Optional[str] = None
    relate_order_no: Optional[str] = None
    sign_xml: Optional[str] = None
