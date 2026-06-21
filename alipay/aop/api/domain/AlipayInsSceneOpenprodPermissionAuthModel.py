#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EcomBuyerDTO import EcomBuyerDTO
from alipay.aop.api.domain.EcomItemDTO import EcomItemDTO
from alipay.aop.api.domain.EcomSellerDTO import EcomSellerDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneOpenprodPermissionAuthModel(AlipayModel):
    auth_type: Optional[str] = None
    buyer: Optional[EcomBuyerDTO] = None
    item: Optional[EcomItemDTO] = None
    login_user_id: Optional[str] = None
    out_session_expiration: Optional[str] = None
    out_session_id: Optional[str] = None
    partner_org_id: Optional[str] = None
    seller: Optional[EcomSellerDTO] = None
