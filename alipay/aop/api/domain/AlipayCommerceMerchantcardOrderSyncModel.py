#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrderDataSyncRequest import OrderDataSyncRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMerchantcardOrderSyncModel(AlipayModel):
    batch_id: Optional[str] = None
    order_data_list: Optional[List[OrderDataSyncRequest]] = None
    sync_type: Optional[str] = None
