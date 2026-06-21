#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SortDeskParam(AlipayModel):
    area_id: Optional[str] = None
    desk_no: Optional[str] = None
    id: Optional[str] = None
    shop_id: Optional[str] = None
    sort: Optional[str] = None
