#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentCustomerDetail(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    cert_no: Optional[str] = None
    cert_no_sha_256: Optional[str] = None
    mobile: Optional[str] = None
    mobile_sha_256: Optional[str] = None
