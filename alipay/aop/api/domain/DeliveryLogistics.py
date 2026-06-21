#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryLogistics(AlipayModel):
    delivery_status: Optional[str] = None
    express_company_code: Optional[str] = None
    express_company_name: Optional[str] = None
    express_no: Optional[str] = None
