#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WaybillMatchInfoObj(AlipayModel):
    logistics_code: Optional[str] = None
    match_type: Optional[str] = None
    waybill_no: Optional[str] = None
