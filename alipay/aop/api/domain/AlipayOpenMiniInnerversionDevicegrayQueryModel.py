#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerversionDevicegrayQueryModel(AlipayModel):
    action_type: Optional[str] = None
    app_origin: Optional[str] = None
    bundle_id: Optional[str] = None
    gray_code: Optional[str] = None
