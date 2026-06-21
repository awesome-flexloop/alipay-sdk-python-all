#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PrizeDetailInfo import PrizeDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RetailActivityPointInfo(AlipayModel):
    activity_name: Optional[str] = None
    activity_type: Optional[str] = None
    end_time: Optional[str] = None
    point_amount_floor: Optional[str] = None
    prize_info: Optional[List[PrizeDetailInfo]] = None
    retail_activity_id: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
