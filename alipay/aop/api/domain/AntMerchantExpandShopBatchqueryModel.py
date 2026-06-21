#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandShopBatchqueryModel(AlipayModel):
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    scene: Optional[str] = None
    store_open_id: Optional[str] = None
