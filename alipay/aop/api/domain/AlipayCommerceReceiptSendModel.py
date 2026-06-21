#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ReceiptOrderDTO import ReceiptOrderDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceReceiptSendModel(AlipayModel):
    order_list: Optional[List[ReceiptOrderDTO]] = None
    record_id: Optional[str] = None
