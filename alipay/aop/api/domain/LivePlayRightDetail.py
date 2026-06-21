#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LivePlayRightDetail(AlipayModel):
    expire_time: Optional[str] = None
    jump_url: Optional[str] = None
    right_amount: Optional[str] = None
    right_desc_text: Optional[str] = None
    right_name_text: Optional[str] = None
    right_title_text: Optional[str] = None
    right_unit: Optional[str] = None
    value_amount: Optional[str] = None
    value_unit: Optional[str] = None
