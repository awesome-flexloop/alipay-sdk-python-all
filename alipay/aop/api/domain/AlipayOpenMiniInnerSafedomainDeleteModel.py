#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerSafedomainDeleteModel(AlipayModel):
    app_origin: Optional[str] = None
    dev_id: Optional[str] = None
    mini_app_id: Optional[str] = None
    mini_app_safe_domain: Optional[str] = None
