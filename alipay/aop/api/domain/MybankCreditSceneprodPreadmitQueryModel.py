#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSceneprodPreadmitQueryModel(AlipayModel):
    customer_name: Optional[str] = None
    org_code: Optional[str] = None
    pre_admit_rule: Optional[str] = None
    product_code: Optional[str] = None
    seq_no: Optional[str] = None
    site: Optional[str] = None
    site_open_id: Optional[str] = None
    site_user_id: Optional[str] = None
