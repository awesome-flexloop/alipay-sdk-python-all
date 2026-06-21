#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpNordermaterialsMaterialsBatchqueryModel(AlipayModel):
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    production_order_no: Optional[str] = None
