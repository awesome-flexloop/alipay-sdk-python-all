#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeCrowdConsultModel(AlipayModel):
    average_amount: Optional[str] = None
    consult_crowd_list: Optional[str] = None
    open_id: Optional[str] = None
    scene: Optional[str] = None
    scene_list: Optional[str] = None
    user_id: Optional[str] = None
