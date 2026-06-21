#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniCloudSupportModifyModel(AlipayModel):
    mini_app_id: Optional[str] = None
    operate_type: Optional[str] = None
    service_type: Optional[str] = None
