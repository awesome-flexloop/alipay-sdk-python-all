#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ReceiptSimpleOrderDTO import ReceiptSimpleOrderDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceReceiptSyncModel(AlipayModel):
    order_list: Optional[List[ReceiptSimpleOrderDTO]] = None
