#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportVehicleownerCampaignOfflineModel(AlipayModel):
    activity_id: Optional[str] = None
    biz_code: Optional[str] = None
    ext_info: Optional[str] = None
    out_biz_id: Optional[str] = None
