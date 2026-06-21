#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AccessPurchaseOrderSend import AccessPurchaseOrderSend
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiSalesKbassetStuffPurordersendSyncModel(AlipayModel):
    purchase_order_sends: Optional[List[AccessPurchaseOrderSend]] = None
