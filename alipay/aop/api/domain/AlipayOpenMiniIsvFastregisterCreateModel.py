#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniIsvFastregisterCreateModel(AlipayModel):
    app_name: Optional[str] = None
    auth_notify_url: Optional[str] = None
    out_order_no: Optional[str] = None
    uid: Optional[str] = None
