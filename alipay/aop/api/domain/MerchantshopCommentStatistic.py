#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantshopCommentStatistic(AlipayModel):
    comment_count: Optional[str] = None
    score: Optional[str] = None
