#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceDecorationInsuranceProductSignModel(AlipayModel):
    contact_info: Optional[str] = None
    contact_user: Optional[str] = None
    credit_code: Optional[str] = None
    name: Optional[str] = None
    pid: Optional[str] = None
    product_type_list: Optional[str] = None
