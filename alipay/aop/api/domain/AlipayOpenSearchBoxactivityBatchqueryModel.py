#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSearchBoxactivityBatchqueryModel(AlipayModel):
    box_id: Optional[str] = None
    merchant_id: Optional[str] = None
    page_number: Optional[str] = None
    page_size: Optional[str] = None
