#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GravityParam import GravityParam
from alipay.aop.api.domain.SecGravityServiceHeader import SecGravityServiceHeader
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskGravityConsultModel(AlipayModel):
    authorized_client_id: Optional[str] = None
    extension: Optional[List[GravityParam]] = None
    header: Optional[SecGravityServiceHeader] = None
    params: Optional[List[GravityParam]] = None
    product_id: Optional[str] = None
    session_token: Optional[str] = None
