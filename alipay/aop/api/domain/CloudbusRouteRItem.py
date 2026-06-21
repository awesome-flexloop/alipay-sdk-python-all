#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CloudbusPredictRItem import CloudbusPredictRItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CloudbusRouteRItem(AlipayModel):
    after: Optional[CloudbusPredictRItem] = None
    before: Optional[CloudbusPredictRItem] = None
    direction: Optional[str] = None
    line_id: Optional[str] = None
    line_name: Optional[str] = None
