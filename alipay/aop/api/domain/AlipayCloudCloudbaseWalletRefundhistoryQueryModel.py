#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseWalletRefundhistoryQueryModel(AlipayModel):
    biz_app_id: Optional[str] = None
    refund_date: Optional[str] = None
