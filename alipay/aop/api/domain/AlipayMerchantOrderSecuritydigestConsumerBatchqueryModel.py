#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantOrderSecuritydigestConsumerBatchqueryModel(AlipayModel):
    buyer_id: Optional[str] = None
    end_time: Optional[str] = None
    merchant_app_id: Optional[str] = None
    size: Optional[str] = None
    start_time: Optional[str] = None
