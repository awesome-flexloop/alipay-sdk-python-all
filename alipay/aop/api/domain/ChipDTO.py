#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Kv import Kv
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChipDTO(AlipayModel):
    amount: Optional[str] = None
    begin_time: Optional[str] = None
    campaign_code: Optional[str] = None
    campaign_id: Optional[str] = None
    chip_id: Optional[str] = None
    end_time: Optional[str] = None
    exchange_status: Optional[str] = None
    issue_time: Optional[str] = None
    param: Optional[Kv] = None
    trigger_time: Optional[str] = None
