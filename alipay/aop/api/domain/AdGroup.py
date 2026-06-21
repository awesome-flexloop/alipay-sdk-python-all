#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Position import Position
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AdGroup(AlipayModel):
    ad_user_id: Optional[str] = None
    crowd_condition: Optional[str] = None
    group_id: Optional[str] = None
    group_name: Optional[str] = None
    plan_id: Optional[str] = None
    position_condition: Optional[List[Position]] = None
    quantity: Optional[str] = None
