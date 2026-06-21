#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AuthTokenApplyExtInfo import AuthTokenApplyExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportOrderauthTokenApplyModel(AlipayModel):
    auth_appid: Optional[str] = None
    auth_industry: Optional[str] = None
    ext_info: Optional[AuthTokenApplyExtInfo] = None
    id_card_number: Optional[str] = None
    open_id: Optional[str] = None
    phone_number: Optional[str] = None
    user_id: Optional[str] = None
    user_info_source: Optional[str] = None
