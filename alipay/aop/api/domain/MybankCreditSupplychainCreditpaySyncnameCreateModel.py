#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Member import Member
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainCreditpaySyncnameCreateModel(AlipayModel):
    apply_time: Optional[str] = None
    channel_tag: Optional[str] = None
    handle_type: Optional[str] = None
    promo_end_time: Optional[str] = None
    promo_start_time: Optional[str] = None
    promo_type: Optional[str] = None
    promo_value: Optional[str] = None
    request_id: Optional[str] = None
    scene_user_id: Optional[str] = None
    seller: Optional[Member] = None
