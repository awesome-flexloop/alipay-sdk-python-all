#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContentPrizeInfoModel import ContentPrizeInfoModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContentExtInfoModel(AlipayModel):
    prize_info_list: Optional[List[ContentPrizeInfoModel]] = None
