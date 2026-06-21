#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsAutoAutoinsprodQuoteQueryModel(AlipayModel):
    enquiry_biz_id: Optional[str] = None
    quote_biz_id: Optional[str] = None
