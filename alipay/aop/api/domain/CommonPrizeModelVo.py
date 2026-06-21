#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommonPrizeModelVo(AlipayModel):
    prize_desc_image_url: Optional[str] = None
    prize_down_desc_text: Optional[str] = None
    prize_name: Optional[str] = None
