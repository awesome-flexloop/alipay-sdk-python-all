#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineMarketingResultpageQueryModel(AlipayModel):
    biztid: Optional[str] = None
    item_id: Optional[str] = None
    request_id: Optional[str] = None
    trade_no: Optional[str] = None
    trade_type: Optional[str] = None
