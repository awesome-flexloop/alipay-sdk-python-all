#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniOrderAnxinitemsellorderBatchqueryModel(AlipayModel):
    create_time: Optional[str] = None
    mini_app_id: Optional[str] = None
    page_size: Optional[str] = None
    page_token: Optional[str] = None
    trade_no: Optional[str] = None
