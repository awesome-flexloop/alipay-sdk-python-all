#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPayafteruseCreditbizorderQueryModel(AlipayModel):
    credit_biz_order_id: Optional[str] = None
    out_order_no: Optional[str] = None
