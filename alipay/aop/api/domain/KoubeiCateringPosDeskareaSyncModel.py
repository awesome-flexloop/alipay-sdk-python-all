#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DeskAreaEntity import DeskAreaEntity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringPosDeskareaSyncModel(AlipayModel):
    desk_area: Optional[DeskAreaEntity] = None
    type: Optional[str] = None
