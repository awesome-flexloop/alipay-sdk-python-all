#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationPromokernelPrizeRecommendModel(AlipayModel):
    alipay_user_unique_identifier: Optional[str] = None
    camp_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    prize_id: Optional[str] = None
