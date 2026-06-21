#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerversionOnlineModel(AlipayModel):
    app_offline_version: Optional[str] = None
    app_online_version: Optional[str] = None
    app_origin: Optional[str] = None
    bundle_id: Optional[str] = None
    inst_code: Optional[str] = None
    mini_app_id: Optional[str] = None
