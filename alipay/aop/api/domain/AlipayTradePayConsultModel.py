#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradePayConsultModel(AlipayModel):
    agreement_no: Optional[str] = None
    apply_amount: Optional[str] = None
    biz_scene: Optional[str] = None
    buyer_id: Optional[str] = None
    consult_phase: Optional[str] = None
    extend_params: Optional[str] = None
    product_code: Optional[str] = None
    request_no: Optional[str] = None
    subject: Optional[str] = None
