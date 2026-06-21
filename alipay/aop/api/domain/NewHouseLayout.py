#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NewHouseLayout(AlipayModel):
    buildings: Optional[str] = None
    constructed_area: Optional[str] = None
    estate_project_id: Optional[str] = None
    external_id: Optional[str] = None
    introduction: Optional[str] = None
    layout_id: Optional[str] = None
    name: Optional[str] = None
    orientation: Optional[str] = None
    price: Optional[str] = None
