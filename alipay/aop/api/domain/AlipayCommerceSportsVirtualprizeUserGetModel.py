#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSportsVirtualprizeUserGetModel(AlipayModel):
    biz_type: Optional[str] = None
    grant_time: Optional[str] = None
    open_id: Optional[str] = None
    out_prize_ids: Optional[str] = None
    status: Optional[str] = None
    user_id: Optional[str] = None
