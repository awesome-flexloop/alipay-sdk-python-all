#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchOrderRequest(AlipayModel):
    apply_id: Optional[str] = None
    apply_type: Optional[str] = None
    brand_template_id: Optional[str] = None
    service_code: Optional[str] = None
    spec_code: Optional[str] = None
