#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderLogisticsInformationRequestDTO(AlipayModel):
    logistics_code: Optional[str] = None
    tracking_no: Optional[str] = None
