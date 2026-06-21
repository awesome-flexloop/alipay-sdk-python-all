#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCardMessageNotifyModel(AlipayModel):
    notify_info: Optional[str] = None
    notify_no: Optional[str] = None
    notify_type: Optional[str] = None
    occur_time: Optional[str] = None
    target_card_no: Optional[str] = None
    target_card_no_type: Optional[str] = None
