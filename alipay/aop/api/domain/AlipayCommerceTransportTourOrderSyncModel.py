#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TourOrderSyncDetail import TourOrderSyncDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportTourOrderSyncModel(AlipayModel):
    scene_codes: Optional[str] = None
    tour_order_list: Optional[List[TourOrderSyncDetail]] = None
