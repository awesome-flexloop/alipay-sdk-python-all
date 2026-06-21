#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSceneprodLoanCancelModel(AlipayModel):
    cancel_reason: Optional[str] = None
    mybk_order_no: Optional[str] = None
    org_code: Optional[str] = None
    out_order_no: Optional[str] = None
    product_code: Optional[str] = None
    site: Optional[str] = None
    site_user_id: Optional[str] = None
