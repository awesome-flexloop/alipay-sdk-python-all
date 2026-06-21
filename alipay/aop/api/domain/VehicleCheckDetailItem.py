#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VehicleCheckDetailItem(AlipayModel):
    check_item_code: Optional[str] = None
    check_item_result: Optional[str] = None
