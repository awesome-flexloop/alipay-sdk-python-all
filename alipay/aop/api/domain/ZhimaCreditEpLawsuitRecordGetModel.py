#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpLawsuitRecordGetModel(AlipayModel):
    company_name: Optional[str] = None
    lawsuit_type: Optional[str] = None
    org_no: Optional[str] = None
    product_code: Optional[str] = None
    transaction_id: Optional[str] = None
