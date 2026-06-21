#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DateTabs(AlipayModel):
    axis_x: Optional[str] = None
    axis_y: Optional[str] = None
    color: Optional[str] = None
    font_size: Optional[str] = None
    use_date_tab: Optional[str] = None
