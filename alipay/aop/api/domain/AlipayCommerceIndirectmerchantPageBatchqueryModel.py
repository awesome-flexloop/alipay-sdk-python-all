#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIndirectmerchantPageBatchqueryModel(AlipayModel):
    audit_status: Optional[str] = None
    business_status: Optional[str] = None
    merchant_name: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
