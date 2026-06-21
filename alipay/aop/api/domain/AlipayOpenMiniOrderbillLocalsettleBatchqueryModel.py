#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniOrderbillLocalsettleBatchqueryModel(AlipayModel):
    page_size: Optional[str] = None
    page_token: Optional[str] = None
    settlement_date: Optional[str] = None
