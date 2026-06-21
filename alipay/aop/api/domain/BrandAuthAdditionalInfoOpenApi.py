#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BrandAppInfoOpenApi import BrandAppInfoOpenApi
from alipay.aop.api.domain.BrandFileInfoOpenApi import BrandFileInfoOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BrandAuthAdditionalInfoOpenApi(AlipayModel):
    brand_app_infos: Optional[List[BrandAppInfoOpenApi]] = None
    brand_op_logo: Optional[BrandFileInfoOpenApi] = None
    brand_use_scene: Optional[str] = None
