#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinancialnetAuthEcsignErrorQueryModel(AlipayModel):
    cert_no: Optional[str] = None
    logon_id: Optional[str] = None
    mobile: Optional[str] = None
    out_order_no: Optional[str] = None
    partner_id: Optional[str] = None
    sign_product_id: Optional[str] = None
