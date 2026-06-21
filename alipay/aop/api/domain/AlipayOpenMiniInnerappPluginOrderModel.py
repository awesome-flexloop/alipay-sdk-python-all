#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerappPluginOrderModel(AlipayModel):
    app_origin: Optional[str] = None
    merchandise_id: Optional[str] = None
    mini_app_id: Optional[str] = None
    request_id: Optional[str] = None
