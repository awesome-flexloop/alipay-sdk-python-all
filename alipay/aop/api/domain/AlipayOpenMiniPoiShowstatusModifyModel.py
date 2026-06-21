#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniPoiShowstatusModifyModel(AlipayModel):
    poi_id: Optional[str] = None
    show_status: Optional[str] = None
