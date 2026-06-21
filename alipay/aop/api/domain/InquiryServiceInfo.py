#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InquiryServiceInfo(AlipayModel):
    platform_code: Optional[str] = None
    pre_unit: Optional[str] = None
    price: Optional[str] = None
    service_mode: Optional[str] = None
    service_name: Optional[str] = None
    service_type: Optional[str] = None
    service_url: Optional[str] = None
