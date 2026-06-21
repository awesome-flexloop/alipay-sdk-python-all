#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KnPrizeInfo(AlipayModel):
    gmt_begin: Optional[str] = None
    gmt_end: Optional[str] = None
    prize_id: Optional[str] = None
    prize_name: Optional[str] = None
    prize_sub_type: Optional[str] = None
    prize_type: Optional[str] = None
