#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PrizeContent import PrizeContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceWaterTaskModifyModel(AlipayModel):
    prize_content: Optional[PrizeContent] = None
    task_end: Optional[str] = None
    task_id: Optional[str] = None
