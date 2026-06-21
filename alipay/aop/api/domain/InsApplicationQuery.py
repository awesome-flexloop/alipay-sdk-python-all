#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsMerchant import InsMerchant
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsApplicationQuery(AlipayModel):
    application_no: Optional[str] = None
    application_status: Optional[str] = None
    merchant: Optional[InsMerchant] = None
    operation_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    prod_code: Optional[str] = None
    trade_no: Optional[str] = None
