#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRetailActivityExchangeModel(AlipayModel):
    biz_no: Optional[str] = None
    open_id: Optional[str] = None
    prize_id: Optional[str] = None
    retail_activity_id: Optional[str] = None
    transfer_info: Optional[str] = None
    user_id: Optional[str] = None
