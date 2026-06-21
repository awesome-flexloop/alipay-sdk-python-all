#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineNbinteractSceneUnbindModel(AlipayModel):
    link_url_type: Optional[str] = None
    sn: Optional[str] = None
    supplier_id: Optional[str] = None
