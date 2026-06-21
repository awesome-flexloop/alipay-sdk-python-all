#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniOrderAnxinitemdeliverBatchqueryModel(AlipayModel):
    card_no: Optional[str] = None
    mini_app_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    trade_no: Optional[str] = None
    use_status: Optional[str] = None
    use_time: Optional[str] = None
