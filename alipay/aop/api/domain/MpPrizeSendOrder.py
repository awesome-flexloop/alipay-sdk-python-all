#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PrizeCustomDisplayInfo import PrizeCustomDisplayInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MpPrizeSendOrder(AlipayModel):
    camp_id: Optional[str] = None
    camp_log_id: Optional[str] = None
    display_name: Optional[str] = None
    extend_field: Optional[str] = None
    out_prize_id: Optional[str] = None
    prize_custom_display_info: Optional[PrizeCustomDisplayInfo] = None
    prize_flag: Optional[str] = None
    prize_id: Optional[str] = None
    prize_log_id: Optional[str] = None
    prize_name: Optional[str] = None
    repeat_trigger_flag: Optional[str] = None
    trigger_result: Optional[str] = None
