#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SiteChargerOrderDTO import SiteChargerOrderDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportChargerOrderinfoSyncModel(AlipayModel):
    site_charger_order: Optional[SiteChargerOrderDTO] = None
