#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InteligentConstraintInfo(AlipayModel):
    crowd_group_id: Optional[str] = None
    item_ids: Optional[str] = None
    min_cost: Optional[str] = None
    suit_shops: Optional[str] = None
    user_win_count: Optional[str] = None
    user_win_frequency: Optional[str] = None
