#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AreaDTO import AreaDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTravelIntlAreaSyncModel(AlipayModel):
    area_info: Optional[AreaDTO] = None
    request_id: Optional[str] = None
