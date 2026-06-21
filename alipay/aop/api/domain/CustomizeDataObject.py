#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CustomizeDataObject(AlipayModel):
    instance_id: Optional[str] = None
    product_code: Optional[str] = None
    tenant_company_name: Optional[str] = None
    tenant_id: Optional[str] = None
