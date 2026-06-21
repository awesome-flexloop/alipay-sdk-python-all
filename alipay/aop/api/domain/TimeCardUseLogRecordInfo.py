#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TimeCardSimpleItemInfo import TimeCardSimpleItemInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TimeCardUseLogRecordInfo(AlipayModel):
    amount: Optional[str] = None
    card_id: Optional[str] = None
    log_id: Optional[str] = None
    log_time: Optional[str] = None
    log_type: Optional[str] = None
    open_id: Optional[str] = None
    time_card_info: Optional[TimeCardSimpleItemInfo] = None
    user_id: Optional[str] = None
