#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoTravelPartnerQueryModel(AlipayModel):
    cur_lbs_poi: Optional[str] = None
    item_id: Optional[str] = None
    request_id: Optional[str] = None
    route_id: Optional[str] = None
    source: Optional[str] = None
    user_id: Optional[str] = None
