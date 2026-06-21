#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Member import Member
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainCreditpayBuyersignCreateModel(AlipayModel):
    buyer: Optional[Member] = None
    buyer_scene_id: Optional[str] = None
    channel_tag: Optional[str] = None
    is_sign_data_auth: Optional[str] = None
    request_id: Optional[str] = None
    trace_id: Optional[str] = None
