#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceMerchantEnterstatusQueryModel(AlipayModel):
    m_short_name: Optional[str] = None
    process_id: Optional[str] = None
    product_code: Optional[str] = None
