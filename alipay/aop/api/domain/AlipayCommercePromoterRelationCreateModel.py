#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommercePromoterRelationCreateModel(AlipayModel):
    merchant_pid: Optional[str] = None
    mini_app_id: Optional[str] = None
    promoter_id: Optional[str] = None
    promoter_open_id: Optional[str] = None
    related_shop_list: Optional[str] = None
    role: Optional[str] = None
    shop_id: Optional[str] = None
    store_id: Optional[str] = None
