#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneStockMiniappMetaCreateModel(AlipayModel):
    ant_app_id: Optional[str] = None
    channel: Optional[str] = None
    inst_app_id: Optional[str] = None
    inst_id: Optional[str] = None
    secret: Optional[str] = None
