#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.WaitRateAlgoItem import WaitRateAlgoItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppAraterWaitratealgorankQueryModel(AlipayModel):
    ext_info: Optional[str] = None
    havana_id: Optional[str] = None
    item_list: Optional[List[WaitRateAlgoItem]] = None
    route_uid: Optional[str] = None
    session_click_item_ids: Optional[str] = None
    session_expo_item_ids: Optional[str] = None
