#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiSalesKbassetStuffFeedbackstockorderSyncModel(AlipayModel):
    erp_order: Optional[str] = None
    ext_info: Optional[str] = None
    feedback_type: Optional[str] = None
