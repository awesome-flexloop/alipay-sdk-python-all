#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditWatchlistBriefGetModel(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    name: Optional[str] = None
    product_code: Optional[str] = None
    transaction_id: Optional[str] = None
