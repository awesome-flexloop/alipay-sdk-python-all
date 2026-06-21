#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LogisticsExternalCarrierInfo(AlipayModel):
    carrier_no: Optional[str] = None
    carrier_status: Optional[str] = None
    carrier_sub_id: Optional[str] = None
    carrier_sub_no: Optional[str] = None
