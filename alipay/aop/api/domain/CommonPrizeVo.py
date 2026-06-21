#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommonPrizeVo(AlipayModel):
    prize_desc: Optional[str] = None
    prize_image_url: Optional[str] = None
    prize_name: Optional[str] = None
    prize_num: Optional[str] = None
