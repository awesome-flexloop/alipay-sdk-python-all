#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalAnttechAmpAigcQueryModel(AlipayModel):
    param_data: Optional[str] = None
    request_id: Optional[str] = None
    social_code: Optional[str] = None
