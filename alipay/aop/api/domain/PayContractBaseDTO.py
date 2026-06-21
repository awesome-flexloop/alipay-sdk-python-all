#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayContractBaseDTO(AlipayModel):
    agreement_no: Optional[str] = None
    agreement_source: Optional[str] = None
    biz_pd_code: Optional[str] = None
    idempotent_no: Optional[str] = None
    ip_role_id: Optional[str] = None
    ip_role_source: Optional[str] = None
    pd_code: Optional[str] = None
    sales_product_code: Optional[str] = None
