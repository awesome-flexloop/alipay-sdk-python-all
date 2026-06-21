#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Kv import Kv
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneStockPokerChipSendModel(AlipayModel):
    amount: Optional[str] = None
    campaign_id: Optional[str] = None
    chip_code: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    param: Optional[List[Kv]] = None
    trigger_time: Optional[str] = None
    user_id: Optional[str] = None
