#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Member import Member
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainCreditpayBuyerunsignCreateModel(AlipayModel):
    ar_no: Optional[str] = None
    buyer: Optional[Member] = None
    buyer_scene_id: Optional[str] = None
    channel_tag: Optional[str] = None
    mybk_auth_scene_code: Optional[str] = None
    mybk_auth_token: Optional[str] = None
    request_id: Optional[str] = None
