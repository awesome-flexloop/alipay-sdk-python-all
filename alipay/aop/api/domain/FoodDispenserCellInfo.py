#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FoodDispenserCellInfo(AlipayModel):
    biz_status: Optional[str] = None
    cell_code: Optional[str] = None
    cell_name: Optional[str] = None
    column_no: Optional[str] = None
    row_no: Optional[str] = None
