#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EpAssistantProductConfig import EpAssistantProductConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpAssistantMembershippackageCreateModel(AlipayModel):
    company_id: Optional[str] = None
    company_name: Optional[str] = None
    order_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    product_config: Optional[EpAssistantProductConfig] = None
    product_sku: Optional[str] = None
