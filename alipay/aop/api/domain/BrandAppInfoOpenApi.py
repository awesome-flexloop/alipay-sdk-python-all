#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BrandAppInfoOpenApi(AlipayModel):
    app_id_b: Optional[str] = None
    app_name: Optional[str] = None
    app_type: Optional[str] = None
