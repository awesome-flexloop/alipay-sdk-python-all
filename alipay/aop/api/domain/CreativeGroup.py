#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreativeGroup(AlipayModel):
    create_time: Optional[str] = None
    descrption: Optional[str] = None
    group_id: Optional[str] = None
    group_name: Optional[str] = None
    item_sum_count: Optional[str] = None
    status: Optional[str] = None
