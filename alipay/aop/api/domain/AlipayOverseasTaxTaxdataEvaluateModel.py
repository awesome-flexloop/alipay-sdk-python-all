#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTaxTaxdataEvaluateModel(AlipayModel):
    evaluation_type: Optional[str] = None
    final_refund_amount: Optional[str] = None
    final_refund_currency: Optional[str] = None
    payment_method_id: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_currency: Optional[str] = None
