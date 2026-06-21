#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TrafficshareCrowdUserSync import TrafficshareCrowdUserSync
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportTrafficshareCrowdSyncModel(AlipayModel):
    biz_crowd_type_identity: Optional[str] = None
    biz_date: Optional[str] = None
    biz_scene: Optional[str] = None
    data_list: Optional[List[TrafficshareCrowdUserSync]] = None
