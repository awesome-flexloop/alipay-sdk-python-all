#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayerAccountDTO(AlipayModel):
    asset_display_name: Optional[str] = None
    asset_type: Optional[str] = None
