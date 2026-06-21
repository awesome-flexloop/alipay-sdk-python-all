#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PostInfo(AlipayModel):
    customer_service_phone: Optional[str] = None
    receiving_address: Optional[str] = None
    receiving_unit: Optional[str] = None
    supplementary_data_info: Optional[str] = None
