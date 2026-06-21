#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OrderAuthCommonExtInfo import OrderAuthCommonExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportOrderauthQueryModel(AlipayModel):
    auth_appid: Optional[str] = None
    auth_industry: Optional[str] = None
    ext_info: Optional[OrderAuthCommonExtInfo] = None
    id_card_number: Optional[str] = None
    open_id: Optional[str] = None
    phone_number: Optional[str] = None
    user_id: Optional[str] = None
