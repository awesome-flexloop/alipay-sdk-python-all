#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MpPrizeInfoModel(AlipayModel):
    certlot_number: Optional[str] = None
    frequency_count: Optional[str] = None
    frequency_type: Optional[str] = None
    prize_end_time: Optional[str] = None
    prize_id: Optional[str] = None
    prize_max_award_limit: Optional[str] = None
    prize_name: Optional[str] = None
    prize_start_time: Optional[str] = None
    prize_total: Optional[str] = None
    prize_type: Optional[str] = None
