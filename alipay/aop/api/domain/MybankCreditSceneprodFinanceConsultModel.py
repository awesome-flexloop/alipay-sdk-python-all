#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSceneprodFinanceConsultModel(AlipayModel):
    customer_name: Optional[str] = None
    ext_param: Optional[str] = None
    org_code: Optional[str] = None
    product_code: Optional[str] = None
    seq_no: Optional[str] = None
    site: Optional[str] = None
    site_user_id: Optional[str] = None
