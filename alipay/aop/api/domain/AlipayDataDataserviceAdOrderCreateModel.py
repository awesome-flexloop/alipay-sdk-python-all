#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OuterTargetingItem import OuterTargetingItem
from alipay.aop.api.domain.SiteStrategy import SiteStrategy
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdOrderCreateModel(AlipayModel):
    biz_token: Optional[str] = None
    charge_type: Optional[str] = None
    end_date: Optional[str] = None
    order_name: Optional[str] = None
    order_outer_id: Optional[str] = None
    principal_id: Optional[str] = None
    profile_id: Optional[str] = None
    sell_mode: Optional[str] = None
    site_strategy: Optional[SiteStrategy] = None
    start_date: Optional[str] = None
    store_id: Optional[str] = None
    targeting_list: Optional[List[OuterTargetingItem]] = None
    user_id: Optional[str] = None
