#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsureCertificateDTO(AlipayModel):
    pre_order_id: Optional[str] = None
    product_code: Optional[str] = None
    quote_id: Optional[str] = None
    recommend_flow_id: Optional[str] = None
