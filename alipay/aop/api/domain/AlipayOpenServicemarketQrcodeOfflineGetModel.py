#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenServicemarketQrcodeOfflineGetModel(AlipayModel):
    app_name: Optional[str] = None
    callback: Optional[str] = None
    merchandise_id: Optional[str] = None
    ticket: Optional[str] = None
