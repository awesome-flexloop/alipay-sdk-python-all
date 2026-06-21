#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AftersaleFundsDetailItem(AlipayModel):
    asset_code: Optional[str] = None
    asset_name: Optional[str] = None
    asset_value: Optional[str] = None
