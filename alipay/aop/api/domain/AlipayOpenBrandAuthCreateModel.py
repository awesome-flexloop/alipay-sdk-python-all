#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BrandAuthAdditionalInfoOpenApi import BrandAuthAdditionalInfoOpenApi
from alipay.aop.api.domain.BrandAuthMaterialInfoOpenApi import BrandAuthMaterialInfoOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenBrandAuthCreateModel(AlipayModel):
    brand_additional_info: Optional[BrandAuthAdditionalInfoOpenApi] = None
    brand_auth_material: Optional[BrandAuthMaterialInfoOpenApi] = None
    brand_id: Optional[str] = None
