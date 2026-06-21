#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarMaintainDataUpdateModel(AlipayModel):
    biz_id: Optional[str] = None
    event_id: Optional[str] = None
    source: Optional[str] = None
    type_id: Optional[str] = None
