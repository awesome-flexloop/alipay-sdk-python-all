#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RetailPointPrizeInfoDTO(AlipayModel):
    discount_amount: Optional[str] = None
    discount_amount_unit: Optional[str] = None
    floor_amount: Optional[str] = None
    join_limit: Optional[str] = None
    nfc_pay: Optional[str] = None
    point_count: Optional[str] = None
    prize_id: Optional[str] = None
    prize_name: Optional[str] = None
    prize_type: Optional[str] = None
    remaining_join_count: Optional[str] = None
    retail_activity_id: Optional[str] = None
    status: Optional[str] = None
