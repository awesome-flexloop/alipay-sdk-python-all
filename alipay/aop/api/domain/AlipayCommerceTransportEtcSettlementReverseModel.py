#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcSettlementReverseModel(AlipayModel):
    biz_agreement_no: Optional[str] = None
    out_order_id: Optional[str] = None
    reverse_reason: Optional[str] = None
