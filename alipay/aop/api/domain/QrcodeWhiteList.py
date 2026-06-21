#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QrcodeWhiteList(AlipayModel):
    app_id_or_domain: Optional[str] = None
    type: Optional[str] = None
