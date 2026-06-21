#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReserveCustomer(AlipayModel):
    customer_birthday: Optional[str] = None
    customer_gender: Optional[str] = None
    customer_identity_no: Optional[str] = None
    customer_identity_type: Optional[str] = None
    customer_medical_status: Optional[str] = None
    customer_mobile_phone: Optional[str] = None
    customer_name: Optional[str] = None
    prepare_pregnancy: Optional[str] = None
