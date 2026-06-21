#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemUnitInfo import ItemUnitInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemPackageInfo(AlipayModel):
    item_units: Optional[List[ItemUnitInfo]] = None
    title: Optional[str] = None
