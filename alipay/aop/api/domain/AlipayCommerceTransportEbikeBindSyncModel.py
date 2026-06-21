#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EbikeBindInfo import EbikeBindInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEbikeBindSyncModel(AlipayModel):
    ebike_bind_list: Optional[List[EbikeBindInfo]] = None
    ebike_source: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
