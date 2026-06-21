#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FuelItemLabelCreateInfo(AlipayModel):
    label_key: Optional[str] = None
    label_value: Optional[str] = None
