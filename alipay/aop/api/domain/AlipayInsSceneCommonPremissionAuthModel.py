#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EcomOrderDTO import EcomOrderDTO
from alipay.aop.api.domain.InsOpenUserDTO import InsOpenUserDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneCommonPremissionAuthModel(AlipayModel):
    auth_type: Optional[str] = None
    holder: Optional[InsOpenUserDTO] = None
    insureds: Optional[List[InsOpenUserDTO]] = None
    login_user_id: Optional[str] = None
    order_dto: Optional[EcomOrderDTO] = None
    out_session_id: Optional[str] = None
    partner_org_id: Optional[str] = None
