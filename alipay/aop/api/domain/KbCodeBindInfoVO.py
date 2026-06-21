#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbCodeBindInfoVO(AlipayModel):
    area_name: Optional[str] = None
    max_pepole_num: Optional[str] = None
    min_pepole_num: Optional[str] = None
    shop_id: Optional[str] = None
    table_name: Optional[str] = None
    table_no: Optional[str] = None
