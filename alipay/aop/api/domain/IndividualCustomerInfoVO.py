#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndividualCustomerInfoVO(AlipayModel):
    cert_no: Optional[str] = None
    contact_email: Optional[str] = None
    mobile_phone: Optional[str] = None
    name: Optional[str] = None
