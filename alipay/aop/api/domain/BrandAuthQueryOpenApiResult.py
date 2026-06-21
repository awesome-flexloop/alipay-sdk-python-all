#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BrandAppInfoOpenApi import BrandAppInfoOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BrandAuthQueryOpenApiResult(AlipayModel):
    brand_app_list: Optional[List[BrandAppInfoOpenApi]] = None
    brand_id: Optional[str] = None
    brand_name: Optional[str] = None
    logo_url: Optional[str] = None
    owner_name: Optional[str] = None
    standard: Optional[str] = None
    status: Optional[str] = None
