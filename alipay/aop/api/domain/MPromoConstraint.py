#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MMemberLevel import MMemberLevel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MPromoConstraint(AlipayModel):
    crowd_type: Optional[str] = None
    member_levels: Optional[List[MMemberLevel]] = None
    need_crowd_flag: Optional[str] = None
    sub_dimension: Optional[str] = None
    sub_win_count: Optional[str] = None
    suit_shop_ids: Optional[str] = None
    total_win_count: Optional[str] = None
