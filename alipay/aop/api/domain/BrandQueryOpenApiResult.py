#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BrandQueryOpenApiResult(AlipayModel):
    brand_name: Optional[str] = None
    brand_no: Optional[str] = None
    logo_url: Optional[str] = None
    owner_name: Optional[str] = None
