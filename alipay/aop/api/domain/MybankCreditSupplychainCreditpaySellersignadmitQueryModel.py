#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Member import Member
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainCreditpaySellersignadmitQueryModel(AlipayModel):
    channel_tag: Optional[str] = None
    request_id: Optional[str] = None
    seller: Optional[Member] = None
    seller_scene_id: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    trace_id: Optional[str] = None
