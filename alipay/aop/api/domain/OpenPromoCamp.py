#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenPromoCamp(AlipayModel):
    camp_alias: Optional[str] = None
    camp_desc: Optional[str] = None
    camp_end_time: Optional[str] = None
    camp_name: Optional[str] = None
    camp_start_time: Optional[str] = None
    camp_type: Optional[str] = None
