#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EnergyExtRequest import EnergyExtRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EnergyGoodRequest(AlipayModel):
    full_energy: Optional[str] = None
    item_name: Optional[str] = None
    items: Optional[List[EnergyExtRequest]] = None
    quantity: Optional[str] = None
