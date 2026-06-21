#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AuthorizeInfo import AuthorizeInfo
from alipay.aop.api.domain.BrandRegistrationInfo import BrandRegistrationInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniMiniappBrandSubmitModel(AlipayModel):
    apply_type: Optional[str] = None
    authorize_info: Optional[AuthorizeInfo] = None
    brand_id: Optional[str] = None
    brand_name: Optional[str] = None
    brand_registration_info: Optional[BrandRegistrationInfo] = None
    id_materials: Optional[str] = None
