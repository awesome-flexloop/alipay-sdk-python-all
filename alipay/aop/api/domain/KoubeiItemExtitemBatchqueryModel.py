#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiItemExtitemBatchqueryModel(AlipayModel):
    brand_code: Optional[str] = None
    category_code: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    title: Optional[str] = None
