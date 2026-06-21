#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpCreditunionTppSubscribeModel(AlipayModel):
    auth_id: Optional[str] = None
    business_person: Optional[str] = None
    ent_name: Optional[str] = None
    merchant_request_id: Optional[str] = None
    product_code: Optional[str] = None
    reg_no: Optional[str] = None
    type: Optional[str] = None
    uscc: Optional[str] = None
