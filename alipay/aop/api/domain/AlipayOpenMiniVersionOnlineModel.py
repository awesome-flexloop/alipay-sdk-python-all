#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniVersionOnlineModel(AlipayModel):
    app_version: Optional[str] = None
    bundle_id: Optional[str] = None
    downgrade: Optional[str] = None
    permit_registration_limit_release: Optional[str] = None
