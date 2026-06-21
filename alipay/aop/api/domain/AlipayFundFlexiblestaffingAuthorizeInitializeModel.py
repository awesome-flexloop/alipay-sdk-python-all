#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PrincipalPartyInfo import PrincipalPartyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundFlexiblestaffingAuthorizeInitializeModel(AlipayModel):
    back_url: Optional[str] = None
    biz_scene: Optional[str] = None
    expire_time: Optional[str] = None
    initialize_code_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    principal_party_info: Optional[PrincipalPartyInfo] = None
    product_code: Optional[str] = None
