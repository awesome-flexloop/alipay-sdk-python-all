#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OuterShopDO import OuterShopDO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderShopactionRecordModel(AlipayModel):
    action_detail: Optional[str] = None
    action_outer_id: Optional[str] = None
    action_type: Optional[str] = None
    date_time: Optional[str] = None
    entity: Optional[str] = None
    industry: Optional[str] = None
    outer_shop_do: Optional[OuterShopDO] = None
    source: Optional[str] = None
    user_id: Optional[str] = None
